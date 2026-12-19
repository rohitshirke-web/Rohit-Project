"""Escalation and dashboard tests (AC-08, AC-09)"""
import pytest
from uuid import uuid4
from datetime import datetime, timedelta

from src.backend.services.escalation_service import (
    EscalationService,
    DashboardService,
)
from src.backend.repositories.escalation_repository import EscalationRepository
from src.backend.repositories.sla_repository import SlaRuleRepository
from src.backend.services.sla_service import SlaService


class TestCreateEscalation:
    """AC-08a: Create escalation for overdue findings"""

    def test_create_escalation_ac08a(self):
        """Create escalation with reason and priority"""
        repo = EscalationRepository(None)
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        service = EscalationService(repo, sla_service)

        finding_id = uuid4()
        escalation = service.escalate_overdue_finding(
            finding_id,
            escalated_by="admin@example.com",
            reason="Past SLA due date by 5 days",
            priority="CRITICAL",
        )

        assert escalation["finding_id"] == finding_id
        assert escalation["state"] == "OPEN"
        assert escalation["priority"] == "CRITICAL"
        assert escalation["reason"] == "Past SLA due date by 5 days"


class TestAcknowledgeEscalation:
    """AC-08b: Acknowledge escalation"""

    def test_acknowledge_escalation_ac08b(self):
        """Track acknowledgment and responder"""
        repo = EscalationRepository(None)
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        service = EscalationService(repo, sla_service)

        finding_id = uuid4()
        escalation = service.escalate_overdue_finding(
            finding_id, "admin@example.com", "Overdue", "HIGH"
        )
        escalation_id = escalation["id"]

        acknowledged = service.acknowledge_escalation(
            escalation_id, "manager@example.com"
        )

        assert acknowledged["state"] == "ACKNOWLEDGED"
        assert acknowledged["acknowledged_by"] == "manager@example.com"
        assert acknowledged["acknowledged_at"] is not None


class TestResolveEscalation:
    """AC-08c: Resolve escalation"""

    def test_resolve_escalation_ac08c(self):
        """Mark escalation as resolved"""
        repo = EscalationRepository(None)
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        service = EscalationService(repo, sla_service)

        finding_id = uuid4()
        escalation = service.escalate_overdue_finding(
            finding_id, "admin@example.com", "Overdue", "HIGH"
        )
        escalation_id = escalation["id"]

        service.acknowledge_escalation(escalation_id, "manager@example.com")
        resolved = service.resolve_escalation(
            escalation_id, "manager@example.com"
        )

        assert resolved["state"] == "RESOLVED"
        assert resolved["resolved_by"] == "manager@example.com"
        assert resolved["resolved_at"] is not None


class TestEscalationNotifications:
    """AC-08d: Notification audit trail"""

    def test_send_escalation_notification_ac08d(self):
        """Record notifications sent (email, Slack, etc.)"""
        repo = EscalationRepository(None)
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        service = EscalationService(repo, sla_service)

        finding_id = uuid4()
        escalation = service.escalate_overdue_finding(
            finding_id, "admin@example.com", "Overdue", "CRITICAL"
        )
        escalation_id = escalation["id"]

        email_notif = service.send_escalation_notification(
            escalation_id, "manager@example.com", "email"
        )
        slack_notif = service.send_escalation_notification(
            escalation_id, "#compliance-team", "slack"
        )

        assert email_notif["channel"] == "email"
        assert slack_notif["channel"] == "slack"
        assert email_notif["sent_at"] is not None

        summary = service.get_escalation_summary(escalation_id)
        assert summary["notifications_sent"] == 2


class TestEscalationSummary:
    """AC-08e: Escalation dashboard view"""

    def test_get_escalation_summary_ac08e(self):
        """Dashboard metrics for escalation"""
        repo = EscalationRepository(None)
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        service = EscalationService(repo, sla_service)

        finding_id = uuid4()
        escalation = service.escalate_overdue_finding(
            finding_id, "admin@example.com", "5 days overdue", "CRITICAL"
        )
        escalation_id = escalation["id"]

        service.acknowledge_escalation(escalation_id, "manager@example.com")

        summary = service.get_escalation_summary(escalation_id)

        assert summary["state"] == "ACKNOWLEDGED"
        assert summary["priority"] == "CRITICAL"
        assert summary["acknowledged_by"] == "manager@example.com"
        assert summary["resolved_by"] is None


class TestComplianceSummary:
    """AC-09a: Compliance dashboard metrics"""

    def test_get_compliance_summary_ac09a(self):
        """Dashboard counts by state and severity"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        escalation_repo = EscalationRepository(None)
        escalation_service = EscalationService(escalation_repo, sla_service)
        dashboard = DashboardService(escalation_service, sla_service)

        now = datetime.utcnow()
        findings = [
            {
                "id": uuid4(),
                "state": "OPEN",
                "severity": "CRITICAL",
                "due_date": now + timedelta(days=1),
            },
            {
                "id": uuid4(),
                "state": "AWAITING_REVIEW",
                "severity": "HIGH",
                "due_date": now + timedelta(days=5),
            },
            {
                "id": uuid4(),
                "state": "REMEDIATED",
                "severity": "MEDIUM",
                "due_date": now - timedelta(days=1),
            },
        ]

        summary = dashboard.get_compliance_summary(findings)

        assert summary["total_findings"] == 3
        assert summary["by_state"]["OPEN"] == 1
        assert summary["by_state"]["AWAITING_REVIEW"] == 1
        assert summary["by_state"]["REMEDIATED"] == 1
        assert summary["by_severity"]["CRITICAL"] == 1
        assert summary["by_severity"]["HIGH"] == 1
        assert summary["by_severity"]["MEDIUM"] == 1
        assert summary["overdue_findings"] == 1


class TestRemediationProgress:
    """AC-09b: Remediation status dashboard"""

    def test_get_remediation_progress_ac09b(self):
        """Track remediation workflow progress"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        escalation_repo = EscalationRepository(None)
        escalation_service = EscalationService(escalation_repo, sla_service)
        dashboard = DashboardService(escalation_service, sla_service)

        remediations = [
            {"id": uuid4(), "state": "OPEN"},
            {"id": uuid4(), "state": "IN_PROGRESS"},
            {"id": uuid4(), "state": "EVIDENCE_UPLOADED"},
            {"id": uuid4(), "state": "APPROVED"},
            {"id": uuid4(), "state": "APPROVED"},
        ]

        progress = dashboard.get_remediation_progress(remediations)

        assert progress["total_remediations"] == 5
        assert progress["approved_remediations"] == 2
        assert progress["remediation_completion_rate"] == 40.0
        assert progress["by_state"]["OPEN"] == 1
        assert progress["by_state"]["APPROVED"] == 2


class TestAuditSummary:
    """AC-09c: Audit lifecycle dashboard"""

    def test_get_audit_summary_ac09c(self):
        """Audit status overview"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        escalation_repo = EscalationRepository(None)
        escalation_service = EscalationService(escalation_repo, sla_service)
        dashboard = DashboardService(escalation_service, sla_service)

        audits = [
            {"id": uuid4(), "state": "PLANNED"},
            {"id": uuid4(), "state": "IN_PROGRESS"},
            {"id": uuid4(), "state": "FINDINGS_RECORDED"},
            {"id": uuid4(), "state": "REMEDIATION_IN_PROGRESS"},
            {"id": uuid4(), "state": "CLOSED"},
            {"id": uuid4(), "state": "CLOSED"},
        ]

        summary = dashboard.get_audit_summary(audits)

        assert summary["total_audits"] == 6
        assert summary["closed_audits"] == 2
        assert summary["audit_completion_rate"] == 33.3
        assert summary["by_state"]["PLANNED"] == 1
        assert summary["by_state"]["CLOSED"] == 2


class TestControlFrameworkCoverage:
    """AC-09d: Control framework implementation status"""

    def test_get_control_framework_coverage_ac09d(self):
        """Control coverage metrics"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        escalation_repo = EscalationRepository(None)
        escalation_service = EscalationService(escalation_repo, sla_service)
        dashboard = DashboardService(escalation_service, sla_service)

        control_ids = [
            uuid4(),
            uuid4(),
            uuid4(),
            uuid4(),
            uuid4(),
        ]

        controls = [{"id": cid} for cid in control_ids]

        findings = [
            {"id": uuid4(), "control_id": control_ids[0]},
            {"id": uuid4(), "control_id": control_ids[0]},
            {"id": uuid4(), "control_id": control_ids[1]},
            {"id": uuid4(), "control_id": control_ids[2]},
        ]

        coverage = dashboard.get_control_framework_coverage(controls, findings)

        assert coverage["total_controls"] == 5
        assert coverage["controls_with_findings"] == 3
        assert coverage["coverage_percentage"] == 60.0
        assert coverage["findings_by_control"][control_ids[0]] == 2
        assert coverage["findings_by_control"][control_ids[1]] == 1
        assert coverage["findings_by_control"][control_ids[2]] == 1


class TestEscalationStateTransitions:
    """AC-08 integration: State machine validation"""

    def test_invalid_escalation_state_transition(self):
        """Cannot skip escalation states"""
        repo = EscalationRepository(None)
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        service = EscalationService(repo, sla_service)

        finding_id = uuid4()
        escalation = service.escalate_overdue_finding(
            finding_id, "admin@example.com", "Overdue", "HIGH"
        )
        escalation_id = escalation["id"]

        with pytest.raises(ValueError, match="Cannot resolve escalation"):
            service.resolve_escalation(escalation_id, "manager@example.com")


class TestDashboardEdgeCases:
    """AC-09 edge cases: Empty data, zero division"""

    def test_compliance_summary_empty_findings(self):
        """Dashboard handles zero findings"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        escalation_repo = EscalationRepository(None)
        escalation_service = EscalationService(escalation_repo, sla_service)
        dashboard = DashboardService(escalation_service, sla_service)

        summary = dashboard.get_compliance_summary([])

        assert summary["total_findings"] == 0
        assert summary["compliance_rate"] == 0

    def test_remediation_progress_empty_remediations(self):
        """Dashboard handles zero remediations"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        escalation_repo = EscalationRepository(None)
        escalation_service = EscalationService(escalation_repo, sla_service)
        dashboard = DashboardService(escalation_service, sla_service)

        progress = dashboard.get_remediation_progress([])

        assert progress["total_remediations"] == 0
        assert progress["remediation_completion_rate"] == 0

    def test_control_coverage_no_findings(self):
        """Dashboard calculates coverage without findings"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)
        escalation_repo = EscalationRepository(None)
        escalation_service = EscalationService(escalation_repo, sla_service)
        dashboard = DashboardService(escalation_service, sla_service)

        controls = [{"id": uuid4()} for _ in range(5)]
        findings = []

        coverage = dashboard.get_control_framework_coverage(controls, findings)

        assert coverage["total_controls"] == 5
        assert coverage["controls_with_findings"] == 0
        assert coverage["coverage_percentage"] == 0.0
