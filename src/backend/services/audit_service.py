"""Audit service layer with state machine"""
from typing import List
from uuid import UUID
from datetime import datetime
from sqlalchemy.orm import Session

from ..domain.exceptions import ClosedAuditImmutableException
from ..repositories.audit_repository import AuditRepository


class AuditService:
    """Service for managing audit lifecycle and state transitions"""

    def __init__(self, session: Session):
        self.session = session
        self.audit_repo = AuditRepository(session)

    def create_audit(self, framework_id: UUID, library_version_id: UUID,
                     auditor_id: UUID, scope: str, target_end_date: datetime) -> dict:
        """Create new audit in PLANNED state (AC-02a)"""
        audit = self.audit_repo.create(
            framework_id=framework_id,
            library_version_id=library_version_id,
            auditor_id=auditor_id,
            scope=scope,
            target_end_date=target_end_date,
        )
        return self._audit_to_dict(audit)

    def get_audit(self, audit_id: UUID) -> dict:
        """Get audit details (AC-02b)"""
        audit = self.audit_repo.get_by_id(audit_id)
        if not audit:
            raise ValueError(f"Audit {audit_id} not found")
        return self._audit_to_dict(audit)

    def transition_to_in_progress(self, audit_id: UUID, actor_id: UUID, reason: str = "") -> dict:
        """Transition audit from PLANNED to IN_PROGRESS (AC-03a)"""
        audit = self.audit_repo.transition_state(
            audit_id=audit_id,
            from_state="PLANNED",
            to_state="IN_PROGRESS",
            actor_id=actor_id,
            reason=reason or "Audit started",
        )
        return self._audit_to_dict(audit)

    def transition_to_findings_recorded(self, audit_id: UUID, actor_id: UUID, reason: str = "") -> dict:
        """Transition audit to FINDINGS_RECORDED (AC-03b)"""
        audit = self.audit_repo.transition_state(
            audit_id=audit_id,
            from_state="IN_PROGRESS",
            to_state="FINDINGS_RECORDED",
            actor_id=actor_id,
            reason=reason or "All findings recorded",
        )
        return self._audit_to_dict(audit)

    def transition_to_remediation_in_progress(self, audit_id: UUID, actor_id: UUID, reason: str = "") -> dict:
        """Transition audit to REMEDIATION_IN_PROGRESS (AC-03c)"""
        audit = self.audit_repo.transition_state(
            audit_id=audit_id,
            from_state="FINDINGS_RECORDED",
            to_state="REMEDIATION_IN_PROGRESS",
            actor_id=actor_id,
            reason=reason or "Remediation work started",
        )
        return self._audit_to_dict(audit)

    def close_audit(self, audit_id: UUID, actor_id: UUID, reason: str = "") -> dict:
        """Close audit - final state (AC-03d)"""
        audit = self.audit_repo.transition_state(
            audit_id=audit_id,
            from_state="REMEDIATION_IN_PROGRESS",
            to_state="CLOSED",
            actor_id=actor_id,
            reason=reason or "Audit closed",
        )
        return self._audit_to_dict(audit)

    def get_audit_history(self, audit_id: UUID) -> List[dict]:
        """Get all state transitions (append-only audit log)"""
        transitions = self.audit_repo.get_state_transitions(audit_id)
        return [
            {
                "transition_id": str(t.transition_id),
                "from_state": t.from_state,
                "to_state": t.to_state,
                "actor_id": str(t.actor_id),
                "reason": t.reason,
                "timestamp": t.timestamp.isoformat(),
            }
            for t in transitions
        ]

    def list_audits_by_framework(self, framework_id: UUID) -> List[dict]:
        """List all audits for framework"""
        audits = self.audit_repo.list_by_framework(framework_id)
        return [self._audit_to_dict(a) for a in audits]

    def list_audits_by_auditor(self, auditor_id: UUID) -> List[dict]:
        """List all audits by auditor"""
        audits = self.audit_repo.list_by_auditor(auditor_id)
        return [self._audit_to_dict(a) for a in audits]

    def _audit_to_dict(self, audit) -> dict:
        """Convert audit model to dict"""
        return {
            "audit_id": str(audit.audit_id),
            "framework_id": str(audit.framework_id),
            "library_version_id": str(audit.library_version_id),
            "auditor_id": str(audit.auditor_id),
            "scope": audit.scope,
            "target_end_date": audit.target_end_date.isoformat() if audit.target_end_date else None,
            "state": audit.state,
            "created_at": audit.created_at.isoformat(),
            "updated_at": audit.updated_at.isoformat(),
            "closed_at": audit.closed_at.isoformat() if audit.closed_at else None,
        }
