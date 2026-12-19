"""Unit tests for finding service (AC-04, AC-07)"""
import pytest
from uuid import uuid4
from datetime import datetime, timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from src.backend.models import Base
from src.backend.services.finding_service import FindingService
from src.backend.domain.exceptions import InvalidFindingStateException, SeparationOfDutiesViolationException


@pytest.fixture
def db_session() -> Session:
    """Create in-memory SQLite database for testing"""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()


class TestRecordFinding:
    """AC-04a: Record finding"""

    def test_record_finding_ac04a(self, db_session: Session):
        """Auditor records finding with control ref, severity, description, evidence ref."""
        service = FindingService(db_session)
        audit_id = uuid4()
        owner_id = uuid4()
        due_date = datetime.utcnow() + timedelta(days=30)

        result = service.record_finding(
            audit_id=audit_id,
            control_id="A.5.1",
            severity="HIGH",
            description="Access control issue",
            evidence_reference="screenshot_123.png",
            owner_id=owner_id,
            due_date=due_date,
            created_by=uuid4(),
        )

        assert result["state"] == "OPEN"
        assert result["severity"] == "HIGH"
        assert result["control_id"] == "A.5.1"
        assert "finding_id" in result


class TestFindingLinking:
    """AC-04b: Link finding to audit and control"""

    def test_finding_linked_to_audit_control_ac04b(self, db_session: Session):
        """Finding is linked to audit and control from audit's library version."""
        service = FindingService(db_session)
        audit_id = uuid4()
        control_id = "A.5.1"

        result = service.record_finding(
            audit_id=audit_id,
            control_id=control_id,
            severity="HIGH",
            description="Test",
            evidence_reference="ref",
            owner_id=uuid4(),
            due_date=datetime.utcnow() + timedelta(days=30),
            created_by=uuid4(),
        )

        assert result["audit_id"] == str(audit_id)
        assert result["control_id"] == control_id


class TestAssignOwner:
    """AC-04c: Assign owner to finding"""

    def test_assign_owner_to_finding_ac04c(self, db_session: Session):
        """Auditor assigns remediation owner. Owner can query findings assigned to them."""
        service = FindingService(db_session)
        owner_id = uuid4()

        finding = service.record_finding(
            audit_id=uuid4(),
            control_id="A.5.1",
            severity="HIGH",
            description="Test",
            evidence_reference="ref",
            owner_id=owner_id,
            due_date=datetime.utcnow() + timedelta(days=30),
            created_by=uuid4(),
        )

        findings = service.list_findings_for_owner(owner_id)

        assert len(findings) == 1
        assert findings[0]["finding_id"] == finding["finding_id"]


class TestEvidenceReference:
    """AC-04d: Record evidence reference"""

    def test_record_evidence_reference_ac04d(self, db_session: Session):
        """Finding captures evidence reference (file metadata)."""
        service = FindingService(db_session)

        result = service.record_finding(
            audit_id=uuid4(),
            control_id="A.5.1",
            severity="HIGH",
            description="Test",
            evidence_reference="evidence_id_xyz",
            owner_id=uuid4(),
            due_date=datetime.utcnow() + timedelta(days=30),
            created_by=uuid4(),
        )

        assert result["evidence_reference"] == "evidence_id_xyz"


class TestSubmitForReview:
    """AC-07a: Move finding to AWAITING_REVIEW"""

    def test_move_finding_to_awaiting_review_ac07a(self, db_session: Session):
        """Owner uploads evidence and moves finding to AWAITING_REVIEW."""
        service = FindingService(db_session)

        created = service.record_finding(
            audit_id=uuid4(),
            control_id="A.5.1",
            severity="HIGH",
            description="Test",
            evidence_reference="ref1",
            owner_id=uuid4(),
            due_date=datetime.utcnow() + timedelta(days=30),
            created_by=uuid4(),
        )
        finding_id = created["finding_id"]

        result = service.submit_for_review(finding_id, uuid4(), "evidence_ref_updated")

        assert result["state"] == "AWAITING_REVIEW"


class TestApproveRemediation:
    """AC-07b: Approve finding as REMEDIATED"""

    def test_approve_finding_as_remediated_ac07b(self, db_session: Session):
        """Reviewer approves finding; transitions to REMEDIATED."""
        service = FindingService(db_session)
        owner_id = uuid4()
        reviewer_id = uuid4()

        created = service.record_finding(
            audit_id=uuid4(),
            control_id="A.5.1",
            severity="HIGH",
            description="Test",
            evidence_reference="ref",
            owner_id=owner_id,
            due_date=datetime.utcnow() + timedelta(days=30),
            created_by=uuid4(),
        )
        finding_id = created["finding_id"]

        service.submit_for_review(finding_id, owner_id, "new_evidence")
        result = service.approve_as_remediated(finding_id, reviewer_id, "Looks good")

        assert result["state"] == "REMEDIATED"


class TestRejectRemediation:
    """AC-07c: Reject finding (RE_OPEN)"""

    def test_reject_finding_as_reopen_ac07c(self, db_session: Session):
        """Reviewer rejects finding; transitions to RE_OPEN with comment."""
        service = FindingService(db_session)
        owner_id = uuid4()
        reviewer_id = uuid4()

        created = service.record_finding(
            audit_id=uuid4(),
            control_id="A.5.1",
            severity="HIGH",
            description="Test",
            evidence_reference="ref",
            owner_id=owner_id,
            due_date=datetime.utcnow() + timedelta(days=30),
            created_by=uuid4(),
        )
        finding_id = created["finding_id"]

        service.submit_for_review(finding_id, owner_id, "evidence")
        result = service.reject_as_reopen(finding_id, reviewer_id, "Need more info")

        assert result["state"] == "RE_OPEN"


class TestSeparationOfDuties:
    """AC-07d: Separation of duties enforcement"""

    def test_separation_of_duties_owner_cannot_approve_ac07d(self, db_session: Session):
        """Owner cannot approve their own remediation."""
        service = FindingService(db_session)
        owner_id = uuid4()

        created = service.record_finding(
            audit_id=uuid4(),
            control_id="A.5.1",
            severity="HIGH",
            description="Test",
            evidence_reference="ref",
            owner_id=owner_id,
            due_date=datetime.utcnow() + timedelta(days=30),
            created_by=uuid4(),
        )
        finding_id = created["finding_id"]

        service.submit_for_review(finding_id, owner_id, "evidence")

        with pytest.raises(SeparationOfDutiesViolationException):
            service.approve_as_remediated(finding_id, owner_id)


class TestTransitionHistory:
    """AC-07e: Transition history is append-only"""

    def test_transition_history_append_only_ac07e(self, db_session: Session):
        """All finding state transitions logged immutably."""
        service = FindingService(db_session)
        owner_id = uuid4()
        reviewer_id = uuid4()

        created = service.record_finding(
            audit_id=uuid4(),
            control_id="A.5.1",
            severity="HIGH",
            description="Test",
            evidence_reference="ref",
            owner_id=owner_id,
            due_date=datetime.utcnow() + timedelta(days=30),
            created_by=uuid4(),
        )
        finding_id = created["finding_id"]

        service.submit_for_review(finding_id, owner_id, "evidence1")
        service.reject_as_reopen(finding_id, reviewer_id, "Need more")
        service.submit_for_review(finding_id, owner_id, "evidence2")
        service.approve_as_remediated(finding_id, reviewer_id)

        history = service.get_finding_history(finding_id)

        assert len(history) == 4
        assert history[0]["to_state"] == "AWAITING_REVIEW"
        assert history[1]["to_state"] == "RE_OPEN"
        assert history[2]["to_state"] == "AWAITING_REVIEW"
        assert history[3]["to_state"] == "REMEDIATED"
