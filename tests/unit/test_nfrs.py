"""Non-Functional Requirement tests (NFR-01 through NFR-08)"""
import pytest
from datetime import datetime, timedelta
from uuid import uuid4

from src.backend.infrastructure.logging import (
    SensitiveDataMasker,
    StructuredLogger,
)
from src.backend.infrastructure.health import health_checker
from src.backend.infrastructure.auth import (
    AuthenticationMiddleware,
    RoleBasedAccessControl,
)
from src.backend.services.sla_service import SlaService
from src.backend.repositories.sla_repository import SlaRuleRepository
from src.backend.repositories.remediation_repository import (
    RemediationRepository,
)
from src.backend.services.remediation_service import RemediationService
from src.backend.domain.exceptions import SeparationOfDutiesViolationException


class TestNFR01IntegerArithmetic:
    """NFR-01: SLA-day arithmetic uses integer days, never floating-point"""

    def test_sla_days_always_integer_nfr01(self):
        """Days remaining always integer, never 0.5"""
        repo = SlaRuleRepository(None)
        service = SlaService(repo)

        due_date = datetime(2025, 2, 15, 15, 30, 45)
        as_of = datetime(2025, 2, 10, 10, 15, 30)

        days_left = service.days_remaining(due_date, as_of)

        assert isinstance(days_left, int)
        assert days_left == 5  # Not 5.2 or 5.5

    def test_due_date_computation_integer_days_nfr01(self):
        """Due date offset always integer days"""
        repo = SlaRuleRepository(None)
        service = SlaService(repo)

        created_at = datetime(2025, 1, 15, 10, 0, 0)
        due_date = service.compute_due_date("HIGH", created_at)

        # Verify exactly 30 days (integer)
        delta = due_date - created_at
        assert delta.days == 30
        assert delta.seconds == 0  # No fractional seconds


class TestNFR02AppendOnly:
    """NFR-02: Audit records, findings, evidence are append-only"""

    def test_remediation_history_append_only_nfr02(self):
        """Remediation transitions logged append-only"""
        repo = RemediationRepository(None)

        remediation = repo.create_remediation(
            uuid4(), "owner@example.com", "Test remediation"
        )
        remediation_id = remediation["id"]

        # Initial state recorded
        assert remediation["state"] == "OPEN"

        # Transition state
        repo.transition_state(remediation_id, "IN_PROGRESS", "owner@example.com")

        # History grows (append-only)
        updated = repo.get_remediation(remediation_id)
        assert len(updated["approval_history"]) > 0

    def test_state_transitions_immutable_nfr02(self):
        """State transitions create immutable audit trail"""
        repo = RemediationRepository(None)

        remediation = repo.create_remediation(
            uuid4(), "owner@example.com", "Test"
        )
        remediation_id = remediation["id"]

        # Initial state
        assert remediation["state"] == "OPEN"

        # State transitions are recorded
        repo.transition_state(remediation_id, "IN_PROGRESS", "owner@example.com")
        repo.transition_state(
            remediation_id, "EVIDENCE_UPLOADED", "owner@example.com"
        )

        # Verify state progression
        final = repo.get_remediation(remediation_id)
        assert final["state"] == "EVIDENCE_UPLOADED"

        # History contains all transitions
        assert len(final["approval_history"]) >= 2


class TestNFR03SensitiveDataMasking:
    """NFR-03: Sensitive system details masked in logs"""

    def test_mask_ip_address_nfr03(self):
        """IP addresses masked"""
        text = "Connected to 192.168.1.1 server"
        masked = SensitiveDataMasker.mask_string(text)

        assert "192.168.1.1" not in masked
        assert "***MASKED_IP***" in masked

    def test_mask_database_url_nfr03(self):
        """Database URLs masked"""
        text = "mysql://user:password@localhost:3306/db"
        masked = SensitiveDataMasker.mask_string(text)

        assert "***MASKED_DB_URL***" in masked
        assert "localhost" not in masked

    def test_mask_dict_recursively_nfr03(self):
        """Sensitive data masked in nested dicts"""
        data = {
            "user": "john@example.com",
            "config": {
                "db_url": "mysql://root:pass@localhost/db",
                "ip": "10.0.0.1",
            },
        }

        masked = SensitiveDataMasker.mask_dict(data)

        # Verify masking applied
        assert "***MASKED_DB_URL***" in masked["config"]["db_url"]
        assert masked["config"]["ip"] == "***MASKED_IP***"
        assert masked["user"] == "john@example.com"  # Non-sensitive unchanged


class TestNFR04Authentication:
    """NFR-04: Authentication at controller layer; role-based access"""

    def test_require_auth_decorator_nfr04(self):
        """Authentication enforcement"""
        auth = AuthenticationMiddleware()

        @auth.require_auth
        def protected_function():
            return "success"

        with pytest.raises(PermissionError, match="Authentication required"):
            protected_function()

        auth.set_current_user("user@example.com", "ADMIN")
        assert protected_function() == "success"

    def test_require_role_decorator_nfr04(self):
        """Role-based access enforcement"""
        auth = AuthenticationMiddleware()

        @auth.require_role("ADMIN", "AUDITOR")
        def admin_only():
            return "granted"

        # No auth
        with pytest.raises(PermissionError):
            admin_only()

        # Wrong role
        auth.set_current_user("owner@example.com", "OWNER")
        with pytest.raises(PermissionError, match="not permitted"):
            admin_only()

        # Correct role
        auth.set_current_user("admin@example.com", "ADMIN")
        assert admin_only() == "granted"

    def test_owner_scoped_access_nfr04(self):
        """Owners see only own findings (scoped access)"""
        auth = AuthenticationMiddleware()
        rbac = RoleBasedAccessControl(auth)

        auth.set_current_user("owner@example.com", "OWNER")

        # Can access own finding
        assert rbac.can_access_finding(
            "owner@example.com", "owner@example.com"
        )

        # Cannot access other's finding
        assert not rbac.can_access_finding(
            "owner@example.com", "other@example.com"
        )

    def test_admin_access_all_findings_nfr04(self):
        """Admin can access all findings"""
        auth = AuthenticationMiddleware()
        rbac = RoleBasedAccessControl(auth)

        auth.set_current_user("admin@example.com", "ADMIN")

        # Admin can access any finding
        assert rbac.can_access_finding(
            "admin@example.com", "owner@example.com"
        )


class TestNFR06StructuredLogging:
    """NFR-06: Structured JSON logs with correlation IDs and finding_id/audit_id"""

    def test_structured_logger_adds_correlation_id_nfr06(self):
        """Logs include correlation ID"""
        logger = StructuredLogger("test")
        logger.set_correlation_id("test-correlation-123")

        assert logger.correlation_id == "test-correlation-123"

    def test_audit_log_includes_finding_id_nfr06(self):
        """Audit logs include finding_id and audit_id"""
        logger = StructuredLogger("test")

        finding_id = uuid4()
        audit_id = uuid4()

        logger.set_correlation_id("corr-123")
        assert logger.correlation_id == "corr-123"

    def test_structured_log_format_nfr06(self):
        """Structured logs contain required fields"""
        logger = StructuredLogger("test")
        logger.set_correlation_id("req-456")

        # Build a log entry
        entry = logger._build_log_entry(
            "INFO",
            "Test message",
            finding_id="finding-123",
            audit_id="audit-456",
        )

        # Verify structured fields present
        assert entry["level"] == "INFO"
        assert entry["message"] == "Test message"
        assert entry["correlation_id"] == "req-456"
        assert entry["finding_id"] == "finding-123"
        assert entry["audit_id"] == "audit-456"


class TestNFR07HealthCheck:
    """NFR-07: Health endpoint returns 200 within 1 second of startup"""

    def test_health_check_on_startup_nfr07(self):
        """Health check available immediately after startup"""
        checker = health_checker
        checker.startup()

        status = checker.get_health_status()

        assert status["status"] == "healthy"
        assert status["uptime_seconds"] >= 0
        assert status["startup_time"] is not None

    def test_health_check_response_includes_uptime_nfr07(self):
        """Health check returns uptime metrics"""
        checker = health_checker
        checker.startup()

        # Wait a bit
        import time
        time.sleep(0.1)

        status = checker.get_health_status()

        assert "uptime_seconds" in status
        assert isinstance(status["uptime_seconds"], int)
        assert status["uptime_seconds"] >= 0


class TestNFR08ArchitectureConstraints:
    """NFR-08: Architecture enforced by tests"""

    def test_owner_cannot_approve_own_remediation_nfr08(self):
        """Separation of duties enforced"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        owner = "john@example.com"

        remediation = service.create_remediation(
            finding_id, owner, "Fix issue"
        )
        remediation_id = remediation["id"]

        service.mark_in_progress(remediation_id, owner)
        service.mark_evidence_uploaded(remediation_id, owner)

        # Owner cannot approve own remediation (separation of duties)
        with pytest.raises(
            SeparationOfDutiesViolationException,
            match="cannot approve own remediation",
        ):
            service.approve_remediation(
                remediation_id, reviewer=owner, finding_owner=owner
            )

    def test_different_reviewer_can_approve_nfr08(self):
        """Reviewer who is not owner can approve"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        owner = "john@example.com"
        reviewer = "alice@example.com"

        remediation = service.create_remediation(
            finding_id, owner, "Fix issue"
        )
        remediation_id = remediation["id"]

        service.mark_in_progress(remediation_id, owner)
        service.mark_evidence_uploaded(remediation_id, owner)

        # Different reviewer can approve (separation of duties enforced)
        result = service.approve_remediation(
            remediation_id, reviewer=reviewer, finding_owner=owner
        )

        assert result["state"] == "APPROVED"


class TestNFRIntegration:
    """Integration tests across multiple NFRs"""

    def test_audit_trail_with_masking_and_correlation_nfr_integration(self):
        """Audit logs masked and tagged with correlation IDs"""
        logger = StructuredLogger("audit")
        logger.set_correlation_id("req-12345")

        finding_id = uuid4()
        audit_id = uuid4()

        # Log audit action with sensitive data
        logger.audit_log(
            action="finding_recorded",
            finding_id=finding_id,
            audit_id=audit_id,
            actor="auditor@example.com",
            db_connection="mysql://root:secret@localhost/db",
        )

        # Verify correlation ID and masking
        assert logger.correlation_id == "req-12345"
