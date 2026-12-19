"""SLA service layer"""
from datetime import datetime, timedelta
from typing import Optional

from ..repositories.sla_repository import SlaRuleRepository


class SlaService:
    """Service for SLA computation with integer-day arithmetic"""

    def __init__(self, sla_repository: SlaRuleRepository):
        self.sla_repo = sla_repository

    def compute_due_date(self, severity: str, created_at: datetime) -> datetime:
        """Compute due date from severity and creation date using integer days

        AC-05a: Due date = created_at + SLA_DAYS (severity-based)
        No floating-point arithmetic; pure integer day offsets.

        Args:
            severity: One of CRITICAL, HIGH, MEDIUM, LOW
            created_at: Finding creation datetime (assumed timezone-aware UTC)

        Returns:
            Due date datetime (same timezone as created_at)
        """
        rule = self.sla_repo.get_rule(severity)
        sla_days = rule["sla_days"]

        due_date = created_at + timedelta(days=sla_days)
        return due_date

    def days_remaining(self, due_date: datetime, as_of: Optional[datetime] = None) -> int:
        """Compute remaining days until due date

        AC-05b: days_remaining = max(0, (due_date - today).days)
        Integer arithmetic only; no fractions.

        Args:
            due_date: The due date to compare against
            as_of: Reference point (defaults to now)

        Returns:
            Integer days remaining (0 if overdue)
        """
        if as_of is None:
            as_of = datetime.utcnow()

        delta = due_date - as_of
        days = delta.days
        return max(0, days)

    def is_escalated(self, due_date: datetime, as_of: Optional[datetime] = None) -> bool:
        """Check if finding is overdue (past due date)

        AC-05c: is_escalated = True if as_of > due_date

        Args:
            due_date: The due date to compare against
            as_of: Reference point (defaults to now)

        Returns:
            True if past due date, False otherwise
        """
        if as_of is None:
            as_of = datetime.utcnow()

        return as_of > due_date

    def get_sla_rule(self, severity: str) -> dict:
        """Get SLA rule for a severity level

        AC-05d: Retrieve versioned SLA rules

        Args:
            severity: One of CRITICAL, HIGH, MEDIUM, LOW

        Returns:
            Rule dict with version and sla_days
        """
        return self.sla_repo.get_rule(severity)

    def get_all_sla_rules(self) -> dict:
        """Get all current SLA rules

        AC-05e: Retrieve all versioned SLA rules

        Returns:
            Dict mapping severity → {version, sla_days, published_at}
        """
        return self.sla_repo.get_all_rules()

    def update_sla_rule(self, severity: str, sla_days: int) -> dict:
        """Update SLA rule (versions immutably)

        AC-05f: Create new rule version; old versions remain in history

        Args:
            severity: One of CRITICAL, HIGH, MEDIUM, LOW
            sla_days: New SLA duration in integer days

        Returns:
            Updated rule dict with new version
        """
        return self.sla_repo.update_rule(severity, sla_days)

    def compute_sla_summary(self, finding: dict, as_of: Optional[datetime] = None) -> dict:
        """Compute SLA metrics for a finding

        AC-05g: Aggregate SLA computations into dashboard/email data

        Args:
            finding: Dict with severity, created_at, due_date keys
            as_of: Reference point (defaults to now)

        Returns:
            Summary dict with days_remaining, is_escalated, etc.
        """
        if as_of is None:
            as_of = datetime.utcnow()

        severity = finding.get("severity")
        created_at = finding.get("created_at")
        due_date = finding.get("due_date")

        days_left = self.days_remaining(due_date, as_of)
        is_overdue = self.is_escalated(due_date, as_of)
        rule = self.get_sla_rule(severity) if severity else None

        return {
            "severity": severity,
            "created_at": created_at.isoformat() if created_at else None,
            "due_date": due_date.isoformat() if due_date else None,
            "days_remaining": days_left,
            "is_overdue": is_overdue,
            "sla_days": rule["sla_days"] if rule else None,
            "rule_version": rule["version"] if rule else None,
        }

    def escalate_findings(self, findings: list, as_of: Optional[datetime] = None) -> list:
        """Flag overdue findings for escalation

        AC-05h: Identify all findings past due date for escalation workflows

        Args:
            findings: List of finding dicts with due_date
            as_of: Reference point (defaults to now)

        Returns:
            Findings with is_escalated flag appended
        """
        if as_of is None:
            as_of = datetime.utcnow()

        for finding in findings:
            due_date = finding.get("due_date")
            finding["is_escalated"] = self.is_escalated(due_date, as_of) if due_date else False

        return findings
