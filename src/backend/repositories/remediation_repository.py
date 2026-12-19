"""Remediation workflow repository layer"""
from typing import List, Optional
from uuid import UUID, uuid4
from datetime import datetime
from sqlalchemy.orm import Session

from ..models import Base  # Placeholder


class RemediationRepository:
    """Repository for remediation workflow and evidence tracking"""

    def __init__(self, session: Session):
        self.session = session
        self.remediations = {}  # In-memory store: id → remediation
        self.evidence = {}  # In-memory store: id → evidence

    def create_remediation(
        self,
        finding_id: UUID,
        owner: str,
        description: str,
    ) -> dict:
        """Create remediation plan for a finding

        AC-06a: Record remediation action with owner and description

        Args:
            finding_id: UUID of the finding
            owner: User responsible for remediation
            description: Remediation action description

        Returns:
            Remediation dict with id, state=OPEN
        """
        remediation_id = uuid4()
        remediation = {
            "id": remediation_id,
            "finding_id": finding_id,
            "owner": owner,
            "description": description,
            "state": "OPEN",  # OPEN → IN_PROGRESS → EVIDENCE_UPLOADED → APPROVED
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "evidence_items": [],
            "approval_history": [],
        }
        self.remediations[remediation_id] = remediation
        return remediation

    def upload_evidence(
        self,
        remediation_id: UUID,
        uploaded_by: str,
        file_name: str,
        file_path: str,
    ) -> dict:
        """Upload evidence supporting remediation

        AC-06b: Record evidence file with uploader info

        Args:
            remediation_id: UUID of remediation plan
            uploaded_by: User uploading the evidence
            file_name: Original file name
            file_path: Storage path

        Returns:
            Evidence dict with id, timestamp
        """
        if remediation_id not in self.remediations:
            raise ValueError(f"Remediation {remediation_id} not found")

        evidence_id = uuid4()
        evidence = {
            "id": evidence_id,
            "remediation_id": remediation_id,
            "file_name": file_name,
            "file_path": file_path,
            "uploaded_by": uploaded_by,
            "uploaded_at": datetime.utcnow(),
            "checksum": "",  # Placeholder for file integrity
        }
        self.evidence[evidence_id] = evidence
        self.remediations[remediation_id]["evidence_items"].append(evidence_id)
        return evidence

    def transition_state(
        self,
        remediation_id: UUID,
        to_state: str,
        transitioned_by: str,
    ) -> dict:
        """Transition remediation state

        AC-06c: State machine validation for remediation workflow
        Valid: OPEN → IN_PROGRESS → EVIDENCE_UPLOADED → APPROVED

        Args:
            remediation_id: UUID of remediation
            to_state: Target state
            transitioned_by: User triggering transition

        Returns:
            Updated remediation dict
        """
        if remediation_id not in self.remediations:
            raise ValueError(f"Remediation {remediation_id} not found")

        remediation = self.remediations[remediation_id]
        from_state = remediation["state"]

        valid_transitions = {
            "OPEN": ["IN_PROGRESS"],
            "IN_PROGRESS": ["EVIDENCE_UPLOADED"],
            "EVIDENCE_UPLOADED": ["APPROVED"],
        }

        if to_state not in valid_transitions.get(from_state, []):
            raise ValueError(
                f"Invalid transition from {from_state} to {to_state}"
            )

        remediation["state"] = to_state
        remediation["updated_at"] = datetime.utcnow()
        remediation["approval_history"].append(
            {
                "from_state": from_state,
                "to_state": to_state,
                "transitioned_by": transitioned_by,
                "at": datetime.utcnow(),
            }
        )
        return remediation

    def get_remediation(self, remediation_id: UUID) -> dict:
        """Retrieve remediation by ID"""
        if remediation_id not in self.remediations:
            raise ValueError(f"Remediation {remediation_id} not found")
        return self.remediations[remediation_id]

    def list_by_finding(self, finding_id: UUID) -> List[dict]:
        """Get all remediations for a finding"""
        return [
            r
            for r in self.remediations.values()
            if r["finding_id"] == finding_id
        ]

    def list_evidence(self, remediation_id: UUID) -> List[dict]:
        """Get all evidence for a remediation"""
        evidence_ids = self.remediations[remediation_id]["evidence_items"]
        return [self.evidence[eid] for eid in evidence_ids]
