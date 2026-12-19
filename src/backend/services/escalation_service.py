"""Escalation and dashboard service layer"""
from typing import List, Optional, Dict
from uuid import UUID
from datetime import datetime

from ..repositories.escalation_repository import EscalationRepository
from ..services.sla_service import SlaService


class EscalationService:
    """Service for escalation workflows"""

    def __init__(
        self,
        escalation_repository: EscalationRepository,
        sla_service: SlaService,
    ):
        self.escalation_repo = escalation_repository
        self.sla_service = sla_service

    def escalate_overdue_finding(
        self,
        finding_id: UUID,
        escalated_by: str,
        reason: str,
        priority: str,
    ) -> dict:
        """Escalate an overdue finding

        AC-08a: Create escalation with reason and priority level

        Args:
            finding_id: UUID of overdue finding
            escalated_by: User triggering escalation
            reason: Why escalated
            priority: CRITICAL, HIGH, MEDIUM, LOW

        Returns:
            Escalation dict
        """
        return self.escalation_repo.create_escalation(
            finding_id, escalated_by, reason, priority
        )

    def acknowledge_escalation(
        self,
        escalation_id: UUID,
        acknowledged_by: str,
    ) -> dict:
        """Acknowledge that escalation was received

        AC-08b: Track acknowledgment and responder

        Args:
            escalation_id: UUID of escalation
            acknowledged_by: User acknowledging

        Returns:
            Updated escalation
        """
        return self.escalation_repo.acknowledge_escalation(
            escalation_id, acknowledged_by
        )

    def resolve_escalation(
        self,
        escalation_id: UUID,
        resolved_by: str,
    ) -> dict:
        """Mark escalation as resolved

        AC-08c: Track resolution

        Args:
            escalation_id: UUID of escalation
            resolved_by: User resolving

        Returns:
            Updated escalation
        """
        return self.escalation_repo.resolve_escalation(
            escalation_id, resolved_by
        )

    def send_escalation_notification(
        self,
        escalation_id: UUID,
        recipient: str,
        channel: str,
    ) -> dict:
        """Record escalation notification

        AC-08d: Audit trail for notifications sent

        Args:
            escalation_id: UUID of escalation
            recipient: Email or user ID
            channel: 'email', 'slack', 'teams', etc.

        Returns:
            Notification dict
        """
        return self.escalation_repo.send_notification(
            escalation_id, recipient, channel
        )

    def get_escalation_summary(self, escalation_id: UUID) -> dict:
        """Get escalation status summary

        AC-08e: Dashboard view of escalation

        Args:
            escalation_id: UUID of escalation

        Returns:
            Summary with state, timestamps, responders
        """
        escalation = self.escalation_repo.get_escalation(escalation_id)

        return {
            "escalation_id": escalation_id,
            "finding_id": escalation["finding_id"],
            "state": escalation["state"],
            "priority": escalation["priority"],
            "reason": escalation["reason"],
            "escalated_by": escalation["escalated_by"],
            "escalated_at": escalation["created_at"].isoformat(),
            "acknowledged_by": escalation["acknowledged_by"],
            "acknowledged_at": (
                escalation["acknowledged_at"].isoformat()
                if escalation["acknowledged_at"]
                else None
            ),
            "resolved_by": escalation["resolved_by"],
            "resolved_at": (
                escalation["resolved_at"].isoformat()
                if escalation["resolved_at"]
                else None
            ),
            "notifications_sent": len(escalation["notifications_sent"]),
        }


class DashboardService:
    """Service for compliance dashboards"""

    def __init__(
        self,
        escalation_service: EscalationService,
        sla_service: SlaService,
    ):
        self.escalation_service = escalation_service
        self.sla_service = sla_service

    def get_compliance_summary(
        self,
        findings: List[dict],
    ) -> dict:
        """Generate compliance dashboard summary

        AC-09a: Dashboard metrics for audit status

        Args:
            findings: List of finding dicts with state, severity, due_date

        Returns:
            Summary with counts by state and severity
        """
        total = len(findings)
        by_state = {}
        by_severity = {}
        overdue_count = 0
        as_of = datetime.utcnow()

        for finding in findings:
            state = finding.get("state", "UNKNOWN")
            severity = finding.get("severity", "UNKNOWN")
            due_date = finding.get("due_date")

            by_state[state] = by_state.get(state, 0) + 1
            by_severity[severity] = by_severity.get(severity, 0) + 1

            if due_date and self.sla_service.is_escalated(due_date, as_of):
                overdue_count += 1

        return {
            "total_findings": total,
            "by_state": by_state,
            "by_severity": by_severity,
            "overdue_findings": overdue_count,
            "compliance_rate": (
                round(100 * (1 - overdue_count / total), 1) if total > 0 else 0
            ),
        }

    def get_remediation_progress(
        self,
        remediations: List[dict],
    ) -> dict:
        """Track remediation workflow progress

        AC-09b: Remediation status dashboard

        Args:
            remediations: List of remediation dicts with state

        Returns:
            Progress metrics by state
        """
        total = len(remediations)
        by_state = {}

        for remediation in remediations:
            state = remediation.get("state", "UNKNOWN")
            by_state[state] = by_state.get(state, 0) + 1

        approved_count = by_state.get("APPROVED", 0)
        progress_pct = (
            round(100 * approved_count / total, 1) if total > 0 else 0
        )

        return {
            "total_remediations": total,
            "by_state": by_state,
            "approved_remediations": approved_count,
            "remediation_completion_rate": progress_pct,
        }

    def get_audit_summary(
        self,
        audits: List[dict],
    ) -> dict:
        """Generate audit lifecycle dashboard

        AC-09c: Audit status overview

        Args:
            audits: List of audit dicts with state

        Returns:
            Audit metrics by state
        """
        total = len(audits)
        by_state = {}

        for audit in audits:
            state = audit.get("state", "UNKNOWN")
            by_state[state] = by_state.get(state, 0) + 1

        closed_count = by_state.get("CLOSED", 0)
        completion_pct = (
            round(100 * closed_count / total, 1) if total > 0 else 0
        )

        return {
            "total_audits": total,
            "by_state": by_state,
            "closed_audits": closed_count,
            "audit_completion_rate": completion_pct,
        }

    def get_control_framework_coverage(
        self,
        controls: List[dict],
        findings: List[dict],
    ) -> dict:
        """Map findings to controls for framework coverage

        AC-09d: Control framework implementation status

        Args:
            controls: List of control dicts with IDs
            findings: List of finding dicts with control_id

        Returns:
            Coverage metrics by framework/category
        """
        control_ids = set(c.get("id") for c in controls)
        findings_by_control = {}

        for finding in findings:
            control_id = finding.get("control_id")
            if control_id:
                findings_by_control[control_id] = (
                    findings_by_control.get(control_id, 0) + 1
                )

        covered_controls = len(
            set(f.get("control_id") for f in findings if f.get("control_id"))
        )
        coverage_pct = (
            round(100 * covered_controls / len(controls), 1)
            if controls
            else 0
        )

        return {
            "total_controls": len(controls),
            "controls_with_findings": covered_controls,
            "coverage_percentage": coverage_pct,
            "findings_by_control": findings_by_control,
        }
