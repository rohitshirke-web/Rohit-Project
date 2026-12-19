"""Remediation workflow service layer"""
from typing import Optional
from uuid import UUID

from ..domain.exceptions import SeparationOfDutiesViolationException
from ..repositories.remediation_repository import RemediationRepository


class RemediationService:
    """Service for remediation workflow and approval"""

    def __init__(self, remediation_repository: RemediationRepository):
        self.remediation_repo = remediation_repository

    def create_remediation(
        self,
        finding_id: UUID,
        owner: str,
        description: str,
    ) -> dict:
        """Create remediation plan for a finding

        AC-06a: Record remediation action with owner assigned

        Args:
            finding_id: UUID of the finding
            owner: User responsible for remediation
            description: What will be done to remediate

        Returns:
            Remediation dict with OPEN state
        """
        return self.remediation_repo.create_remediation(
            finding_id, owner, description
        )

    def upload_evidence(
        self,
        remediation_id: UUID,
        uploaded_by: str,
        file_name: str,
        file_path: str,
    ) -> dict:
        """Upload supporting evidence

        AC-06b: Record evidence file with metadata and timestamp

        Args:
            remediation_id: UUID of remediation
            uploaded_by: User uploading evidence
            file_name: Original filename
            file_path: Storage path

        Returns:
            Evidence dict
        """
        return self.remediation_repo.upload_evidence(
            remediation_id, uploaded_by, file_name, file_path
        )

    def mark_in_progress(
        self,
        remediation_id: UUID,
        marked_by: str,
    ) -> dict:
        """Mark remediation as in progress

        AC-06c: Transition OPEN → IN_PROGRESS

        Args:
            remediation_id: UUID of remediation
            marked_by: User marking transition

        Returns:
            Updated remediation
        """
        return self.remediation_repo.transition_state(
            remediation_id, "IN_PROGRESS", marked_by
        )

    def mark_evidence_uploaded(
        self,
        remediation_id: UUID,
        marked_by: str,
    ) -> dict:
        """Mark evidence as fully uploaded

        AC-06c: Transition IN_PROGRESS → EVIDENCE_UPLOADED

        Args:
            remediation_id: UUID of remediation
            marked_by: User marking transition

        Returns:
            Updated remediation
        """
        return self.remediation_repo.transition_state(
            remediation_id, "EVIDENCE_UPLOADED", marked_by
        )

    def approve_remediation(
        self,
        remediation_id: UUID,
        reviewer: str,
        finding_owner: str,
    ) -> dict:
        """Approve remediation (reviewer must not be owner)

        AC-06d: Separation of duties - owner cannot approve own remediation

        Args:
            remediation_id: UUID of remediation
            reviewer: User approving remediation
            finding_owner: Original finding owner

        Returns:
            Updated remediation

        Raises:
            SeparationOfDutiesViolationException if reviewer == owner
        """
        if reviewer == finding_owner:
            raise SeparationOfDutiesViolationException(
                f"Finding owner ({finding_owner}) cannot approve own remediation"
            )

        return self.remediation_repo.transition_state(
            remediation_id, "APPROVED", reviewer
        )

    def reject_remediation(
        self,
        remediation_id: UUID,
        reviewer: str,
        reason: str,
    ) -> dict:
        """Reject remediation (revert to IN_PROGRESS)

        AC-06e: Reviewer can reject and require more evidence

        Args:
            remediation_id: UUID of remediation
            reviewer: User rejecting
            reason: Why it was rejected

        Returns:
            Updated remediation (state = REJECTED)
        """
        remediation = self.remediation_repo.get_remediation(remediation_id)

        remediation["state"] = "REJECTED"
        remediation["rejection_reason"] = reason
        remediation["rejected_by"] = reviewer
        remediation["rejection_at"] = __import__("datetime").datetime.utcnow()
        remediation["approval_history"].append(
            {
                "from_state": "EVIDENCE_UPLOADED",
                "to_state": "REJECTED",
                "transitioned_by": reviewer,
                "reason": reason,
                "at": __import__("datetime").datetime.utcnow(),
            }
        )

        return remediation

    def get_remediation_status(self, remediation_id: UUID) -> dict:
        """Get current remediation status with evidence summary

        AC-06f: Dashboard metrics - remediation progress

        Args:
            remediation_id: UUID of remediation

        Returns:
            Status dict with state, evidence count, approval chain
        """
        remediation = self.remediation_repo.get_remediation(remediation_id)
        evidence_list = self.remediation_repo.list_evidence(remediation_id)

        return {
            "remediation_id": remediation_id,
            "state": remediation["state"],
            "owner": remediation["owner"],
            "description": remediation["description"],
            "evidence_count": len(evidence_list),
            "created_at": remediation["created_at"].isoformat(),
            "updated_at": remediation["updated_at"].isoformat(),
            "approval_chain": remediation["approval_history"],
        }

    def list_remediations_by_finding(self, finding_id: UUID) -> list:
        """Get all remediations for a finding

        AC-06g: Retrieve remediation history

        Args:
            finding_id: UUID of finding

        Returns:
            List of remediation dicts
        """
        return self.remediation_repo.list_by_finding(finding_id)

    def get_evidence_manifest(self, remediation_id: UUID) -> dict:
        """Get evidence upload manifest for audit trail

        AC-06h: Append-only evidence audit log

        Args:
            remediation_id: UUID of remediation

        Returns:
            Manifest with all evidence items and metadata
        """
        remediation = self.remediation_repo.get_remediation(remediation_id)
        evidence_list = self.remediation_repo.list_evidence(remediation_id)

        return {
            "remediation_id": remediation_id,
            "total_evidence_items": len(evidence_list),
            "evidence": [
                {
                    "id": str(e["id"]),
                    "file_name": e["file_name"],
                    "uploaded_by": e["uploaded_by"],
                    "uploaded_at": e["uploaded_at"].isoformat(),
                }
                for e in evidence_list
            ],
        }
