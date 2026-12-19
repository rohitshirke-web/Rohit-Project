"""Remediation workflow tests (AC-06)"""
import pytest
from uuid import uuid4

from src.backend.services.remediation_service import RemediationService
from src.backend.repositories.remediation_repository import RemediationRepository
from src.backend.domain.exceptions import SeparationOfDutiesViolationException


class TestCreateRemediation:
    """AC-06a: Create remediation plan"""

    def test_create_remediation_plan_ac06a(self):
        """Create remediation with owner and description"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        owner = "john@example.com"
        description = "Apply security patch to database server"

        remediation = service.create_remediation(finding_id, owner, description)

        assert remediation["finding_id"] == finding_id
        assert remediation["owner"] == owner
        assert remediation["description"] == description
        assert remediation["state"] == "OPEN"
        assert remediation["evidence_items"] == []


class TestUploadEvidence:
    """AC-06b: Upload supporting evidence"""

    def test_upload_evidence_ac06b(self):
        """Upload evidence file with metadata"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        evidence = service.upload_evidence(
            remediation_id,
            uploaded_by="john@example.com",
            file_name="patch-report.pdf",
            file_path="/evidence/remediation-123/patch-report.pdf",
        )

        assert evidence["file_name"] == "patch-report.pdf"
        assert evidence["uploaded_by"] == "john@example.com"
        assert evidence["remediation_id"] == remediation_id

        # Verify evidence linked to remediation
        updated = service.get_remediation_status(remediation_id)
        assert updated["evidence_count"] == 1

    def test_upload_multiple_evidence_items_ac06b(self):
        """Multiple evidence uploads tracked"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        for i in range(3):
            service.upload_evidence(
                remediation_id,
                uploaded_by="john@example.com",
                file_name=f"evidence-{i}.pdf",
                file_path=f"/evidence/remediation-123/evidence-{i}.pdf",
            )

        status = service.get_remediation_status(remediation_id)
        assert status["evidence_count"] == 3


class TestRemediationStateTransitions:
    """AC-06c: State machine for remediation workflow"""

    def test_transition_open_to_in_progress_ac06c(self):
        """OPEN → IN_PROGRESS transition"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        updated = service.mark_in_progress(remediation_id, "john@example.com")
        assert updated["state"] == "IN_PROGRESS"

    def test_transition_in_progress_to_evidence_uploaded_ac06c(self):
        """IN_PROGRESS → EVIDENCE_UPLOADED transition"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        service.mark_in_progress(remediation_id, "john@example.com")
        updated = service.mark_evidence_uploaded(
            remediation_id, "john@example.com"
        )
        assert updated["state"] == "EVIDENCE_UPLOADED"

    def test_transition_evidence_uploaded_to_approved_ac06c(self):
        """EVIDENCE_UPLOADED → APPROVED transition"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        service.mark_in_progress(remediation_id, "john@example.com")
        service.mark_evidence_uploaded(remediation_id, "john@example.com")

        updated = service.approve_remediation(
            remediation_id,
            reviewer="alice@example.com",  # Different user
            finding_owner="john@example.com",
        )
        assert updated["state"] == "APPROVED"

    def test_invalid_state_transition_ac06c(self):
        """Invalid transitions rejected"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        with pytest.raises(ValueError, match="Invalid transition"):
            service.mark_evidence_uploaded(remediation_id, "john@example.com")


class TestApprovalWorkflow:
    """AC-06d: Approval workflow with separation of duties"""

    def test_approval_requires_reviewer_different_from_owner_ac06d(self):
        """Reviewer must not be finding owner"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        owner = "john@example.com"
        remediation = service.create_remediation(finding_id, owner, "Apply patch")
        remediation_id = remediation["id"]

        service.mark_in_progress(remediation_id, owner)
        service.mark_evidence_uploaded(remediation_id, owner)

        with pytest.raises(
            SeparationOfDutiesViolationException,
            match="cannot approve own remediation",
        ):
            service.approve_remediation(
                remediation_id,
                reviewer=owner,  # Same as owner
                finding_owner=owner,
            )

    def test_approval_succeeds_with_different_reviewer_ac06d(self):
        """Approval succeeds when reviewer != owner"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        owner = "john@example.com"
        reviewer = "alice@example.com"

        remediation = service.create_remediation(
            finding_id, owner, "Apply patch"
        )
        remediation_id = remediation["id"]

        service.mark_in_progress(remediation_id, owner)
        service.mark_evidence_uploaded(remediation_id, owner)

        updated = service.approve_remediation(
            remediation_id, reviewer=reviewer, finding_owner=owner
        )
        assert updated["state"] == "APPROVED"


class TestRejectRemediation:
    """AC-06e: Reject remediation and require more evidence"""

    def test_reject_remediation_requires_reason_ac06e(self):
        """Rejections tracked with reason"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        service.mark_in_progress(remediation_id, "john@example.com")
        service.mark_evidence_uploaded(remediation_id, "john@example.com")

        rejected = service.reject_remediation(
            remediation_id,
            reviewer="alice@example.com",
            reason="Missing compliance report",
        )

        assert rejected["state"] == "REJECTED"
        assert rejected["rejection_reason"] == "Missing compliance report"
        assert rejected["rejected_by"] == "alice@example.com"


class TestRemediationStatus:
    """AC-06f: Dashboard metrics for remediation progress"""

    def test_get_remediation_status_includes_metrics_ac06f(self):
        """Status includes state, evidence count, approval chain"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        service.upload_evidence(
            remediation_id,
            "john@example.com",
            "report.pdf",
            "/evidence/report.pdf",
        )

        status = service.get_remediation_status(remediation_id)
        assert status["state"] == "OPEN"
        assert status["evidence_count"] == 1
        assert status["owner"] == "john@example.com"
        assert isinstance(status["approval_chain"], list)


class TestRemediationHistory:
    """AC-06g: Retrieve remediation history"""

    def test_list_remediations_by_finding_ac06g(self):
        """All remediations for a finding retrieved"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()

        for i in range(3):
            service.create_remediation(
                finding_id,
                f"owner{i}@example.com",
                f"Remediation action {i}",
            )

        remediations = service.list_remediations_by_finding(finding_id)
        assert len(remediations) == 3

        for r in remediations:
            assert r["finding_id"] == finding_id


class TestEvidenceAuditTrail:
    """AC-06h: Append-only evidence audit log"""

    def test_evidence_manifest_tracks_upload_history_ac06h(self):
        """Evidence audit trail immutable and complete"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        service.upload_evidence(
            remediation_id,
            "john@example.com",
            "first-report.pdf",
            "/evidence/first.pdf",
        )
        service.upload_evidence(
            remediation_id,
            "alice@example.com",
            "second-report.pdf",
            "/evidence/second.pdf",
        )

        manifest = service.get_evidence_manifest(remediation_id)
        assert manifest["total_evidence_items"] == 2
        assert manifest["evidence"][0]["file_name"] == "first-report.pdf"
        assert manifest["evidence"][0]["uploaded_by"] == "john@example.com"
        assert manifest["evidence"][1]["file_name"] == "second-report.pdf"
        assert manifest["evidence"][1]["uploaded_by"] == "alice@example.com"

        assert "uploaded_at" in manifest["evidence"][0]
        assert "uploaded_at" in manifest["evidence"][1]


class TestRemediationApprovalChain:
    """Additional integration tests for approval chain"""

    def test_approval_chain_records_transitions_ac06_integration(self):
        """Full approval chain tracked in history"""
        repo = RemediationRepository(None)
        service = RemediationService(repo)

        finding_id = uuid4()
        remediation = service.create_remediation(
            finding_id, "john@example.com", "Apply patch"
        )
        remediation_id = remediation["id"]

        service.mark_in_progress(remediation_id, "john@example.com")
        service.mark_evidence_uploaded(remediation_id, "john@example.com")
        service.approve_remediation(
            remediation_id,
            reviewer="alice@example.com",
            finding_owner="john@example.com",
        )

        status = service.get_remediation_status(remediation_id)
        chain = status["approval_chain"]

        assert len(chain) == 3
        assert chain[0]["from_state"] == "OPEN"
        assert chain[0]["to_state"] == "IN_PROGRESS"
        assert chain[1]["from_state"] == "IN_PROGRESS"
        assert chain[1]["to_state"] == "EVIDENCE_UPLOADED"
        assert chain[2]["from_state"] == "EVIDENCE_UPLOADED"
        assert chain[2]["to_state"] == "APPROVED"
