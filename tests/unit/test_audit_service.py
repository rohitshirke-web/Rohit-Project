"""Unit tests for audit service (AC-02, AC-03)"""
import pytest
from uuid import uuid4
from datetime import datetime, timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from src.backend.models import Base
from src.backend.services.audit_service import AuditService
from src.backend.domain.exceptions import InvalidAuditStateException, ClosedAuditImmutableException


@pytest.fixture
def db_session() -> Session:
    """Create in-memory SQLite database for testing"""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()


class TestAuditCreation:
    """AC-02a: Create audit plan"""

    def test_create_audit_plan_ac02a(self, db_session: Session):
        """Auditor creates an audit plan with framework, scope, and target end date."""
        service = AuditService(db_session)
        framework_id = uuid4()
        library_id = uuid4()
        auditor_id = uuid4()
        target_date = datetime.utcnow() + timedelta(days=30)

        result = service.create_audit(
            framework_id=framework_id,
            library_version_id=library_id,
            auditor_id=auditor_id,
            scope="Full compliance audit",
            target_end_date=target_date,
        )

        assert result["state"] == "PLANNED"
        assert result["scope"] == "Full compliance audit"
        assert "audit_id" in result
        assert result["framework_id"] == str(framework_id)


class TestAuditRetrieval:
    """AC-02b: Retrieve audit plan"""

    def test_retrieve_audit_plan_ac02b(self, db_session: Session):
        """Auditor retrieves audit plan details including framework, scope, target end date, and state."""
        service = AuditService(db_session)
        framework_id = uuid4()
        library_id = uuid4()
        auditor_id = uuid4()

        created = service.create_audit(
            framework_id=framework_id,
            library_version_id=library_id,
            auditor_id=auditor_id,
            scope="Scope here",
            target_end_date=datetime.utcnow() + timedelta(days=30),
        )
        audit_id = created["audit_id"]

        retrieved = service.get_audit(audit_id)

        assert retrieved["audit_id"] == audit_id
        assert retrieved["state"] == "PLANNED"
        assert retrieved["scope"] == "Scope here"


class TestTransitionToInProgress:
    """AC-03a: Transition to IN_PROGRESS"""

    def test_transition_planned_to_in_progress_ac03a(self, db_session: Session):
        """Auditor transitions audit from PLANNED to IN_PROGRESS."""
        service = AuditService(db_session)

        created = service.create_audit(
            framework_id=uuid4(),
            library_version_id=uuid4(),
            auditor_id=uuid4(),
            scope="Test audit",
            target_end_date=datetime.utcnow() + timedelta(days=30),
        )
        audit_id = created["audit_id"]

        result = service.transition_to_in_progress(audit_id, uuid4(), "Starting audit")

        assert result["state"] == "IN_PROGRESS"
        assert result["updated_at"] is not None


class TestTransitionToFindingsRecorded:
    """AC-03b: Transition to FINDINGS_RECORDED"""

    def test_transition_in_progress_to_findings_recorded_ac03b(self, db_session: Session):
        """Auditor transitions to FINDINGS_RECORDED after recording findings."""
        service = AuditService(db_session)

        created = service.create_audit(
            framework_id=uuid4(),
            library_version_id=uuid4(),
            auditor_id=uuid4(),
            scope="Test",
            target_end_date=datetime.utcnow() + timedelta(days=30),
        )
        audit_id = created["audit_id"]

        service.transition_to_in_progress(audit_id, uuid4(), "")
        result = service.transition_to_findings_recorded(audit_id, uuid4(), "")

        assert result["state"] == "FINDINGS_RECORDED"


class TestTransitionToRemediationInProgress:
    """AC-03c: Transition to REMEDIATION_IN_PROGRESS"""

    def test_transition_findings_to_remediation_ac03c(self, db_session: Session):
        """Auditor transitions to REMEDIATION_IN_PROGRESS."""
        service = AuditService(db_session)

        created = service.create_audit(
            framework_id=uuid4(),
            library_version_id=uuid4(),
            auditor_id=uuid4(),
            scope="Test",
            target_end_date=datetime.utcnow() + timedelta(days=30),
        )
        audit_id = created["audit_id"]

        service.transition_to_in_progress(audit_id, uuid4(), "")
        service.transition_to_findings_recorded(audit_id, uuid4(), "")
        result = service.transition_to_remediation_in_progress(audit_id, uuid4(), "")

        assert result["state"] == "REMEDIATION_IN_PROGRESS"


class TestCloseAudit:
    """AC-03d: Close audit"""

    def test_close_audit_ac03d(self, db_session: Session):
        """Auditor closes audit after all findings remediated."""
        service = AuditService(db_session)

        created = service.create_audit(
            framework_id=uuid4(),
            library_version_id=uuid4(),
            auditor_id=uuid4(),
            scope="Test",
            target_end_date=datetime.utcnow() + timedelta(days=30),
        )
        audit_id = created["audit_id"]

        service.transition_to_in_progress(audit_id, uuid4(), "")
        service.transition_to_findings_recorded(audit_id, uuid4(), "")
        service.transition_to_remediation_in_progress(audit_id, uuid4(), "")
        result = service.close_audit(audit_id, uuid4(), "All complete")

        assert result["state"] == "CLOSED"
        assert result["closed_at"] is not None


class TestInvalidTransition:
    """AC-03e: Reject invalid state transition"""

    def test_invalid_state_transition_ac03e(self, db_session: Session):
        """Invalid state transitions are rejected with explicit error."""
        service = AuditService(db_session)

        created = service.create_audit(
            framework_id=uuid4(),
            library_version_id=uuid4(),
            auditor_id=uuid4(),
            scope="Test",
            target_end_date=datetime.utcnow() + timedelta(days=30),
        )
        audit_id = created["audit_id"]

        with pytest.raises(InvalidAuditStateException):
            service.close_audit(audit_id, uuid4(), "")


class TestClosedAuditImmutable:
    """AC-03f: Prevent modification of closed audits"""

    def test_closed_audit_immutable_ac03f(self, db_session: Session):
        """Closed audits cannot be modified."""
        service = AuditService(db_session)

        created = service.create_audit(
            framework_id=uuid4(),
            library_version_id=uuid4(),
            auditor_id=uuid4(),
            scope="Test",
            target_end_date=datetime.utcnow() + timedelta(days=30),
        )
        audit_id = created["audit_id"]

        service.transition_to_in_progress(audit_id, uuid4(), "")
        service.transition_to_findings_recorded(audit_id, uuid4(), "")
        service.transition_to_remediation_in_progress(audit_id, uuid4(), "")
        service.close_audit(audit_id, uuid4(), "")

        with pytest.raises(ClosedAuditImmutableException):
            service.transition_to_in_progress(audit_id, uuid4(), "")


class TestAuditHistory:
    """Test append-only audit trail"""

    def test_audit_state_history_appends(self, db_session: Session):
        """State transitions create append-only records"""
        service = AuditService(db_session)

        created = service.create_audit(
            framework_id=uuid4(),
            library_version_id=uuid4(),
            auditor_id=uuid4(),
            scope="Test",
            target_end_date=datetime.utcnow() + timedelta(days=30),
        )
        audit_id = created["audit_id"]

        service.transition_to_in_progress(audit_id, uuid4(), "Started")
        service.transition_to_findings_recorded(audit_id, uuid4(), "Done recording")
        service.transition_to_remediation_in_progress(audit_id, uuid4(), "Remediation")

        history = service.get_audit_history(audit_id)

        assert len(history) == 3
        assert history[0]["to_state"] == "IN_PROGRESS"
        assert history[1]["to_state"] == "FINDINGS_RECORDED"
        assert history[2]["to_state"] == "REMEDIATION_IN_PROGRESS"
