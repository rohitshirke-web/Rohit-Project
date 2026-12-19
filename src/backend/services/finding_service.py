"""Finding service layer"""
from typing import List
from uuid import UUID
from datetime import datetime
from sqlalchemy.orm import Session

from ..domain.exceptions import SeparationOfDutiesViolationException, InvalidFindingStateException
from ..repositories.finding_repository import FindingRepository


class FindingService:
    """Service for managing findings and remediation workflow"""

    def __init__(self, session: Session):
        self.session = session
        self.finding_repo = FindingRepository(session)

    def record_finding(self, audit_id: UUID, control_id: str, severity: str,
                      description: str, evidence_reference: str, owner_id: UUID,
                      due_date: datetime, created_by: UUID) -> dict:
        """Record finding in OPEN state (AC-04a)"""
        finding = self.finding_repo.create(
            audit_id=audit_id,
            control_id=control_id,
            severity=severity,
            description=description,
            evidence_reference=evidence_reference,
            owner_id=owner_id,
            due_date=due_date,
            created_by=created_by,
        )
        return self._finding_to_dict(finding)

    def get_finding(self, finding_id: UUID) -> dict:
        """Get finding details"""
        finding = self.finding_repo.get_by_id(finding_id)
        if not finding:
            raise ValueError(f"Finding {finding_id} not found")
        return self._finding_to_dict(finding)

    def submit_for_review(self, finding_id: UUID, actor_id: UUID,
                         evidence_reference: str = None, comment: str = None) -> dict:
        """Move finding to AWAITING_REVIEW from OPEN or RE_OPEN (AC-07a)"""
        finding = self.finding_repo.get_by_id(finding_id)
        if not finding:
            raise ValueError(f"Finding {finding_id} not found")

        from_state = finding.state
        if from_state not in ["OPEN", "RE_OPEN"]:
            raise InvalidFindingStateException(from_state, "AWAITING_REVIEW")

        result = self.finding_repo.transition_state(
            finding_id=finding_id,
            from_state=from_state,
            to_state="AWAITING_REVIEW",
            actor_id=actor_id,
            comment=comment or "Submitted for review",
            evidence_reference=evidence_reference,
        )
        return self._finding_to_dict(result)

    def approve_as_remediated(self, finding_id: UUID, reviewer_id: UUID,
                             comment: str = None) -> dict:
        """Approve finding as REMEDIATED (AC-07b)"""
        finding = self.finding_repo.get_by_id(finding_id)
        if not finding:
            raise ValueError(f"Finding {finding_id} not found")

        # Separation of duties: reviewer cannot be owner
        if reviewer_id == finding.owner_id:
            raise SeparationOfDutiesViolationException(
                "Remediation owner cannot approve their own finding"
            )

        result = self.finding_repo.transition_state(
            finding_id=finding_id,
            from_state="AWAITING_REVIEW",
            to_state="REMEDIATED",
            actor_id=reviewer_id,
            comment=comment or "Remediation approved",
        )
        return self._finding_to_dict(result)

    def reject_as_reopen(self, finding_id: UUID, reviewer_id: UUID,
                        comment: str = None) -> dict:
        """Reject finding, return to OPEN (AC-07c)"""
        finding = self.finding_repo.get_by_id(finding_id)
        if not finding:
            raise ValueError(f"Finding {finding_id} not found")

        # Separation of duties: reviewer cannot be owner
        if reviewer_id == finding.owner_id:
            raise SeparationOfDutiesViolationException(
                "Remediation owner cannot reject their own finding"
            )

        result = self.finding_repo.transition_state(
            finding_id=finding_id,
            from_state="AWAITING_REVIEW",
            to_state="RE_OPEN",
            actor_id=reviewer_id,
            comment=comment or "Remediation rejected",
        )
        return self._finding_to_dict(result)

    def get_finding_history(self, finding_id: UUID) -> List[dict]:
        """Get complete finding state history (append-only)"""
        transitions = self.finding_repo.get_state_transitions(finding_id)
        return [
            {
                "transition_id": str(t.transition_id),
                "from_state": t.from_state,
                "to_state": t.to_state,
                "actor_id": str(t.actor_id),
                "comment": t.comment,
                "evidence_reference": t.evidence_reference,
                "timestamp": t.timestamp.isoformat(),
            }
            for t in transitions
        ]

    def list_findings_for_audit(self, audit_id: UUID) -> List[dict]:
        """List all findings for audit"""
        findings = self.finding_repo.list_by_audit(audit_id)
        return [self._finding_to_dict(f) for f in findings]

    def list_findings_for_owner(self, owner_id: UUID) -> List[dict]:
        """List findings assigned to owner (role-scoped access - AC-04c)"""
        findings = self.finding_repo.list_by_owner(owner_id)
        return [self._finding_to_dict(f) for f in findings]

    def list_awaiting_review(self) -> List[dict]:
        """List findings awaiting review"""
        findings = self.finding_repo.list_awaiting_review()
        return [self._finding_to_dict(f) for f in findings]

    def list_overdue_findings(self) -> List[dict]:
        """List overdue findings (AC-08 support)"""
        findings = self.finding_repo.list_overdue()
        return [self._finding_to_dict(f) for f in findings]

    def _finding_to_dict(self, finding) -> dict:
        """Convert finding model to dict"""
        days_remaining = max(0, (finding.due_date - datetime.utcnow()).days)
        return {
            "finding_id": str(finding.finding_id),
            "audit_id": str(finding.audit_id),
            "control_id": finding.control_id,
            "severity": finding.severity,
            "description": finding.description,
            "evidence_reference": finding.evidence_reference,
            "owner_id": str(finding.owner_id),
            "state": finding.state,
            "due_date": finding.due_date.isoformat(),
            "days_remaining": days_remaining,
            "is_overdue": datetime.utcnow() > finding.due_date,
            "created_at": finding.created_at.isoformat(),
            "created_by": str(finding.created_by),
        }
