"""Audit repository layer"""
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import and_

from ..models import AuditModel, AuditStateTransitionModel
from ..domain.exceptions import InvalidAuditStateException, ClosedAuditImmutableException


class AuditRepository:
    """Repository for audits and state transitions"""

    def __init__(self, session: Session):
        self.session = session

    def create(self, framework_id: UUID, library_version_id: UUID, auditor_id: UUID,
               scope: str, target_end_date: datetime) -> AuditModel:
        """Create a new audit in PLANNED state"""
        audit = AuditModel(
            framework_id=framework_id,
            library_version_id=library_version_id,
            auditor_id=auditor_id,
            scope=scope,
            target_end_date=target_end_date,
            state="PLANNED",
        )
        self.session.add(audit)
        self.session.commit()
        return audit

    def get_by_id(self, audit_id: UUID) -> AuditModel:
        """Get audit by ID"""
        audit = self.session.query(AuditModel).filter(
            AuditModel.audit_id == audit_id
        ).first()
        return audit

    def transition_state(self, audit_id: UUID, from_state: str, to_state: str,
                        actor_id: UUID, reason: str) -> AuditModel:
        """Transition audit to new state (append-only)"""
        audit = self.get_by_id(audit_id)
        if not audit:
            raise ValueError(f"Audit {audit_id} not found")

        if audit.state == "CLOSED":
            raise ClosedAuditImmutableException(str(audit_id))

        if audit.state != from_state:
            raise InvalidAuditStateException(audit.state, to_state)

        # Validate transition is allowed
        self._validate_transition(audit.state, to_state)

        # Create state transition record (append-only)
        transition = AuditStateTransitionModel(
            audit_id=audit_id,
            from_state=from_state,
            to_state=to_state,
            actor_id=actor_id,
            reason=reason,
        )
        self.session.add(transition)

        # Update audit state
        audit.state = to_state
        if to_state == "CLOSED":
            audit.closed_at = datetime.utcnow()

        audit.updated_at = datetime.utcnow()
        self.session.commit()
        return audit

    def _validate_transition(self, from_state: str, to_state: str) -> None:
        """Validate state transition is allowed"""
        valid_transitions = {
            "PLANNED": ["IN_PROGRESS"],
            "IN_PROGRESS": ["FINDINGS_RECORDED"],
            "FINDINGS_RECORDED": ["REMEDIATION_IN_PROGRESS"],
            "REMEDIATION_IN_PROGRESS": ["CLOSED"],
            "CLOSED": [],
        }

        if to_state not in valid_transitions.get(from_state, []):
            raise InvalidAuditStateException(from_state, to_state)

    def get_state_transitions(self, audit_id: UUID) -> List[AuditStateTransitionModel]:
        """Get all state transitions for audit (append-only audit log)"""
        return self.session.query(AuditStateTransitionModel).filter(
            AuditStateTransitionModel.audit_id == audit_id
        ).order_by(AuditStateTransitionModel.timestamp).all()

    def list_by_framework(self, framework_id: UUID) -> List[AuditModel]:
        """List all audits for framework"""
        return self.session.query(AuditModel).filter(
            AuditModel.framework_id == framework_id
        ).order_by(AuditModel.created_at.desc()).all()

    def list_by_auditor(self, auditor_id: UUID) -> List[AuditModel]:
        """List all audits by auditor"""
        return self.session.query(AuditModel).filter(
            AuditModel.auditor_id == auditor_id
        ).order_by(AuditModel.created_at.desc()).all()
