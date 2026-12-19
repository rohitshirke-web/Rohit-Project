"""Escalation workflow repository layer"""
from typing import List, Optional
from uuid import UUID, uuid4
from datetime import datetime
from sqlalchemy.orm import Session

from ..models import Base  # Placeholder


class EscalationRepository:
    """Repository for escalation workflows and tracking"""

    def __init__(self, session: Session):
        self.session = session
        self.escalations = {}  # In-memory store: id → escalation

    def create_escalation(
        self,
        finding_id: UUID,
        escalated_by: str,
        reason: str,
        priority: str,
    ) -> dict:
        """Create escalation for overdue finding

        AC-08a: Record escalation with reason and priority

        Args:
            finding_id: UUID of overdue finding
            escalated_by: User triggering escalation
            reason: Why escalated (e.g., "Past SLA due date")
            priority: CRITICAL, HIGH, MEDIUM, LOW

        Returns:
            Escalation dict with OPEN state
        """
        escalation_id = uuid4()
        escalation = {
            "id": escalation_id,
            "finding_id": finding_id,
            "escalated_by": escalated_by,
            "reason": reason,
            "priority": priority,
            "state": "OPEN",  # OPEN → ACKNOWLEDGED → RESOLVED
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "acknowledged_at": None,
            "acknowledged_by": None,
            "resolved_at": None,
            "resolved_by": None,
            "notifications_sent": [],
        }
        self.escalations[escalation_id] = escalation
        return escalation

    def acknowledge_escalation(
        self,
        escalation_id: UUID,
        acknowledged_by: str,
    ) -> dict:
        """Acknowledge escalation (OPEN → ACKNOWLEDGED)

        AC-08b: Track acknowledgment and responder info

        Args:
            escalation_id: UUID of escalation
            acknowledged_by: User acknowledging

        Returns:
            Updated escalation
        """
        if escalation_id not in self.escalations:
            raise ValueError(f"Escalation {escalation_id} not found")

        escalation = self.escalations[escalation_id]
        if escalation["state"] != "OPEN":
            raise ValueError(
                f"Cannot acknowledge escalation in {escalation['state']} state"
            )

        escalation["state"] = "ACKNOWLEDGED"
        escalation["acknowledged_at"] = datetime.utcnow()
        escalation["acknowledged_by"] = acknowledged_by
        escalation["updated_at"] = datetime.utcnow()
        return escalation

    def resolve_escalation(
        self,
        escalation_id: UUID,
        resolved_by: str,
    ) -> dict:
        """Resolve escalation (ACKNOWLEDGED → RESOLVED)

        AC-08c: Track resolution and resolver

        Args:
            escalation_id: UUID of escalation
            resolved_by: User resolving

        Returns:
            Updated escalation
        """
        if escalation_id not in self.escalations:
            raise ValueError(f"Escalation {escalation_id} not found")

        escalation = self.escalations[escalation_id]
        if escalation["state"] != "ACKNOWLEDGED":
            raise ValueError(
                f"Cannot resolve escalation in {escalation['state']} state"
            )

        escalation["state"] = "RESOLVED"
        escalation["resolved_at"] = datetime.utcnow()
        escalation["resolved_by"] = resolved_by
        escalation["updated_at"] = datetime.utcnow()
        return escalation

    def send_notification(
        self,
        escalation_id: UUID,
        recipient: str,
        channel: str,
    ) -> dict:
        """Record escalation notification sent

        AC-08d: Audit trail for notifications (email, Slack, etc.)

        Args:
            escalation_id: UUID of escalation
            recipient: Email or user ID
            channel: 'email', 'slack', 'teams', etc.

        Returns:
            Notification dict with timestamp
        """
        if escalation_id not in self.escalations:
            raise ValueError(f"Escalation {escalation_id} not found")

        notification = {
            "id": uuid4(),
            "escalation_id": escalation_id,
            "recipient": recipient,
            "channel": channel,
            "sent_at": datetime.utcnow(),
        }
        self.escalations[escalation_id]["notifications_sent"].append(
            notification
        )
        return notification

    def get_escalation(self, escalation_id: UUID) -> dict:
        """Retrieve escalation by ID"""
        if escalation_id not in self.escalations:
            raise ValueError(f"Escalation {escalation_id} not found")
        return self.escalations[escalation_id]

    def list_by_finding(self, finding_id: UUID) -> List[dict]:
        """Get all escalations for a finding"""
        return [
            e
            for e in self.escalations.values()
            if e["finding_id"] == finding_id
        ]

    def list_open_escalations(self) -> List[dict]:
        """Get all open escalations (requires action)"""
        return [
            e
            for e in self.escalations.values()
            if e["state"] in ["OPEN", "ACKNOWLEDGED"]
        ]
