"""SLA engine tests (AC-05)"""
import pytest
from datetime import datetime, timedelta

from src.backend.services.sla_service import SlaService
from src.backend.repositories.sla_repository import SlaRuleRepository


class TestSlaComputeDueDate:
    """AC-05a: Compute due date from severity and creation date"""

    def test_compute_due_date_critical_severity_ac05a(self):
        """CRITICAL severity = 7 days"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        created_at = datetime(2025, 1, 15, 10, 0, 0)
        due_date = sla_service.compute_due_date("CRITICAL", created_at)

        expected = datetime(2025, 1, 22, 10, 0, 0)
        assert due_date == expected
        assert (due_date - created_at).days == 7

    def test_compute_due_date_high_severity_ac05a(self):
        """HIGH severity = 30 days"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        created_at = datetime(2025, 1, 15, 10, 0, 0)
        due_date = sla_service.compute_due_date("HIGH", created_at)

        expected = datetime(2025, 2, 14, 10, 0, 0)
        assert due_date == expected
        assert (due_date - created_at).days == 30

    def test_compute_due_date_medium_severity_ac05a(self):
        """MEDIUM severity = 60 days"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        created_at = datetime(2025, 1, 15, 10, 0, 0)
        due_date = sla_service.compute_due_date("MEDIUM", created_at)

        expected = datetime(2025, 3, 16, 10, 0, 0)
        assert due_date == expected
        assert (due_date - created_at).days == 60

    def test_compute_due_date_low_severity_ac05a(self):
        """LOW severity = 90 days"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        created_at = datetime(2025, 1, 15, 10, 0, 0)
        due_date = sla_service.compute_due_date("LOW", created_at)

        expected = datetime(2025, 4, 15, 10, 0, 0)
        assert due_date == expected
        assert (due_date - created_at).days == 90


class TestDaysRemaining:
    """AC-05b: Compute remaining days with integer arithmetic"""

    def test_days_remaining_not_due_ac05b(self):
        """Days remaining > 0 when not yet due"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        due_date = datetime(2025, 2, 15, 10, 0, 0)
        as_of = datetime(2025, 2, 10, 10, 0, 0)

        days_left = sla_service.days_remaining(due_date, as_of)
        assert days_left == 5

    def test_days_remaining_due_today_ac05b(self):
        """Days remaining = 0 on due date"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        due_date = datetime(2025, 2, 15, 10, 0, 0)
        as_of = datetime(2025, 2, 15, 9, 59, 59)

        days_left = sla_service.days_remaining(due_date, as_of)
        assert days_left == 0

    def test_days_remaining_overdue_ac05b(self):
        """Days remaining = 0 when overdue (clamped to 0, not negative)"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        due_date = datetime(2025, 2, 15, 10, 0, 0)
        as_of = datetime(2025, 2, 20, 10, 0, 0)

        days_left = sla_service.days_remaining(due_date, as_of)
        assert days_left == 0  # max(0, negative) = 0


class TestIsEscalated:
    """AC-05c: Flag findings past due date"""

    def test_is_escalated_not_overdue_ac05c(self):
        """is_escalated = False before due date"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        due_date = datetime(2025, 2, 15, 10, 0, 0)
        as_of = datetime(2025, 2, 10, 10, 0, 0)

        is_escalated = sla_service.is_escalated(due_date, as_of)
        assert is_escalated is False

    def test_is_escalated_at_due_time_ac05c(self):
        """is_escalated = False at exact due time"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        due_date = datetime(2025, 2, 15, 10, 0, 0)
        as_of = datetime(2025, 2, 15, 10, 0, 0)

        is_escalated = sla_service.is_escalated(due_date, as_of)
        assert is_escalated is False

    def test_is_escalated_one_minute_past_ac05c(self):
        """is_escalated = True one minute past due"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        due_date = datetime(2025, 2, 15, 10, 0, 0)
        as_of = datetime(2025, 2, 15, 10, 1, 0)

        is_escalated = sla_service.is_escalated(due_date, as_of)
        assert is_escalated is True


class TestSlaRuleRetrieval:
    """AC-05d: Retrieve versioned SLA rules"""

    def test_get_sla_rule_critical_ac05d(self):
        """Retrieve CRITICAL rule"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        rule = sla_service.get_sla_rule("CRITICAL")
        assert rule["version"] == 1
        assert rule["sla_days"] == 7

    def test_get_sla_rule_all_severities_ac05d(self):
        """All 4 severities retrievable"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        for severity, expected_days in [
            ("CRITICAL", 7),
            ("HIGH", 30),
            ("MEDIUM", 60),
            ("LOW", 90),
        ]:
            rule = sla_service.get_sla_rule(severity)
            assert rule["sla_days"] == expected_days


class TestGetAllSlaRules:
    """AC-05e: Retrieve all SLA rules"""

    def test_get_all_sla_rules_ac05e(self):
        """All rules returned as dict"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        all_rules = sla_service.get_all_sla_rules()
        assert len(all_rules) == 4
        assert "CRITICAL" in all_rules
        assert "HIGH" in all_rules
        assert "MEDIUM" in all_rules
        assert "LOW" in all_rules

        assert all_rules["CRITICAL"]["sla_days"] == 7
        assert all_rules["HIGH"]["sla_days"] == 30
        assert all_rules["MEDIUM"]["sla_days"] == 60
        assert all_rules["LOW"]["sla_days"] == 90


class TestUpdateSlaRule:
    """AC-05f: Version SLA rules immutably"""

    def test_update_sla_rule_creates_new_version_ac05f(self):
        """Updating rule increments version"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        old_rule = sla_service.get_sla_rule("CRITICAL")
        assert old_rule["version"] == 1
        assert old_rule["sla_days"] == 7

        new_rule = sla_service.update_sla_rule("CRITICAL", 10)
        assert new_rule["version"] == 2
        assert new_rule["sla_days"] == 10

        # Fetch again to verify
        current = sla_service.get_sla_rule("CRITICAL")
        assert current["version"] == 2
        assert current["sla_days"] == 10


class TestComputeSummary:
    """AC-05g: Aggregate SLA metrics for dashboards"""

    def test_compute_sla_summary_ac05g(self):
        """SLA summary includes all metrics"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        created_at = datetime(2025, 1, 15, 10, 0, 0)
        due_date = datetime(2025, 1, 22, 10, 0, 0)
        as_of = datetime(2025, 1, 20, 10, 0, 0)

        finding = {
            "severity": "CRITICAL",
            "created_at": created_at,
            "due_date": due_date,
        }

        summary = sla_service.compute_sla_summary(finding, as_of)
        assert summary["severity"] == "CRITICAL"
        assert summary["days_remaining"] == 2  # Jan 22 - Jan 20
        assert summary["is_overdue"] is False
        assert summary["sla_days"] == 7
        assert summary["rule_version"] == 1


class TestEscalateFindings:
    """AC-05h: Identify overdue findings for escalation"""

    def test_escalate_findings_mixed_status_ac05h(self):
        """Flag some findings as escalated, leave others normal"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        as_of = datetime(2025, 2, 15, 10, 0, 0)
        findings = [
            {"id": "F1", "due_date": datetime(2025, 2, 10, 10, 0, 0)},  # Overdue
            {"id": "F2", "due_date": datetime(2025, 2, 20, 10, 0, 0)},  # Not due
            {"id": "F3", "due_date": datetime(2025, 2, 15, 10, 0, 1)},  # Not yet escalated (1 sec in future)
        ]

        escalated = sla_service.escalate_findings(findings, as_of)
        assert escalated[0]["is_escalated"] is True
        assert escalated[1]["is_escalated"] is False
        assert escalated[2]["is_escalated"] is False


class TestSlaEdgeCases:
    """Edge cases: leap years, month boundaries"""

    def test_leap_year_february_29_ac05_edge(self):
        """Due date crosses leap day correctly"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        # 2024 is leap year; Feb 29 exists
        created_at = datetime(2024, 2, 20, 10, 0, 0)
        due_date = sla_service.compute_due_date("HIGH", created_at)

        expected = datetime(2024, 3, 21, 10, 0, 0)
        assert due_date == expected
        assert (due_date - created_at).days == 30

    def test_month_boundary_january_to_february_ac05_edge(self):
        """Due date crosses Jan→Feb boundary"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        created_at = datetime(2025, 1, 25, 10, 0, 0)
        due_date = sla_service.compute_due_date("HIGH", created_at)

        expected = datetime(2025, 2, 24, 10, 0, 0)
        assert due_date == expected

    def test_year_boundary_december_to_january_ac05_edge(self):
        """Due date crosses year boundary"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        created_at = datetime(2024, 12, 20, 10, 0, 0)
        due_date = sla_service.compute_due_date("HIGH", created_at)

        expected = datetime(2025, 1, 19, 10, 0, 0)
        assert due_date == expected
        assert (due_date - created_at).days == 30

    def test_integer_day_arithmetic_no_floats_ac05_edge(self):
        """Days remaining always integer (never 0.5)"""
        sla_repo = SlaRuleRepository(None)
        sla_service = SlaService(sla_repo)

        due_date = datetime(2025, 2, 15, 15, 30, 45)
        as_of = datetime(2025, 2, 10, 10, 15, 30)

        days_left = sla_service.days_remaining(due_date, as_of)
        assert isinstance(days_left, int)
        assert days_left == 5
