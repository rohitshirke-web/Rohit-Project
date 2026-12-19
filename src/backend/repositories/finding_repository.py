"""Finding repository layer"""
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import and_

from ..models import FindingModel, FindingStateTransitionModel
from ..domain.exceptions import InvalidFindingStateException


class FindingRepository:
    """Repository for findings and state transitions"""

    def __init__(self, session: Session):
        self.session = session

    def create(self, audit_id: UUID, control_id: str, severity: str, description: str,
               evidence_reference: str, owner_id: UUID, due_date: datetime,
               created_by: UUID) -> FindingModel:
        """Create a new finding in OPEN state"""
        finding = FindingModel(
            audit_id=audit_id,
            control_id=control_id,
            severity=severity,
            description=description,
            evidence_reference=evidence_reference,
            owner_id=owner_id,
            state="OPEN",
            due_date=due_date,
            created_by=created_by,
        )
        self.session.add(finding)
        self.session.commit()
        return finding

    def get_by_id(self, finding_id: UUID) -> FindingModel:
        """Get finding by ID"""
        finding = self.session.query(FindingModel).filter(
            FindingModel.finding_id == finding_id
        ).first()
        return finding

    def transition_state(self, finding_id: UUID, from_state: str, to_state: str,
                        actor_id: UUID, comment: str = None,
                        evidence_reference: str = None) -> FindingModel:
        """Transition finding to new state (append-only)"""
        finding = self.get_by_id(finding_id)
        if not finding:
            raise ValueError(f"Finding {finding_id} not found")

        if finding.state != from_state:
            raise InvalidFindingStateException(finding.state, to_state)

        self._validate_transition(finding.state, to_state)

        # Create state transition record (append-only)
        transition = FindingStateTransitionModel(
            finding_id=finding_id,
            from_state=from_state,
            to_state=to_state,
            actor_id=actor_id,
            comment=comment,
            evidence_reference=evidence_reference,
        )
        self.session.add(transition)

        # Update finding state
        finding.state = to_state
        self.session.commit()
        return finding

    def _validate_transition(self, from_state: str, to_state: str) -> None:
        """Validate state transition is allowed"""
        valid_transitions = {
            "OPEN": ["AWAITING_REVIEW"],
            "AWAITING_REVIEW": ["REMEDIATED", "RE_OPEN"],
            "REMEDIATED": [],
            "RE_OPEN": ["AWAITING_REVIEW"],
        }

        if to_state not in valid_transitions.get(from_state, []):
            raise InvalidFindingStateException(from_state, to_state)

    def get_state_transitions(self, finding_id: UUID) -> List[FindingStateTransitionModel]:
        """Get all state transitions for finding (append-only audit log)"""
        return self.session.query(FindingStateTransitionModel).filter(
            FindingStateTransitionModel.finding_id == finding_id
        ).order_by(FindingStateTransitionModel.timestamp).all()

    def list_by_audit(self, audit_id: UUID) -> List[FindingModel]:
        """List all findings for audit"""
        return self.session.query(FindingModel).filter(
            FindingModel.audit_id == audit_id
        ).order_by(FindingModel.created_at).all()

    def list_by_owner(self, owner_id: UUID) -> List[FindingModel]:
        """List findings assigned to owner (role-scoped access)"""
        return self.session.query(FindingModel).filter(
            FindingModel.owner_id == owner_id
        ).order_by(FindingModel.due_date).all()

    def list_awaiting_review(self) -> List[FindingModel]:
        """List findings awaiting review"""
        return self.session.query(FindingModel).filter(
            FindingModel.state == "AWAITING_REVIEW"
        ).order_by(FindingModel.severity).all()

    def list_overdue(self) -> List[FindingModel]:
        """List overdue findings (not remediated and past due date)"""
        return self.session.query(FindingModel).filter(
            and_(
                FindingModel.due_date < datetime.utcnow(),
                FindingModel.state != "REMEDIATED"
            )
        ).order_by(FindingModel.due_date).all()
