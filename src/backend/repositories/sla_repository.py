"""SLA repository layer"""
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from sqlalchemy.orm import Session

from ..models import Base  # Placeholder for SlaRule model


class SlaRuleRepository:
    """Repository for SLA rules (versioned)"""

    def __init__(self, session: Session):
        self.session = session
        # In-memory SLA rules for MVP
        self.rules = {
            "CRITICAL": {"version": 1, "sla_days": 7, "published_at": datetime.utcnow()},
            "HIGH": {"version": 1, "sla_days": 30, "published_at": datetime.utcnow()},
            "MEDIUM": {"version": 1, "sla_days": 60, "published_at": datetime.utcnow()},
            "LOW": {"version": 1, "sla_days": 90, "published_at": datetime.utcnow()},
        }

    def get_rule(self, severity: str) -> dict:
        """Get current (latest published) SLA rule for severity"""
        if severity not in self.rules:
            raise ValueError(f"Unknown severity: {severity}")
        return self.rules[severity]

    def get_all_rules(self) -> dict:
        """Get all current SLA rules"""
        return self.rules

    def update_rule(self, severity: str, sla_days: int) -> dict:
        """Update SLA rule (creates new version)"""
        if severity not in self.rules:
            raise ValueError(f"Unknown severity: {severity}")

        old_version = self.rules[severity]["version"]
        self.rules[severity] = {
            "version": old_version + 1,
            "sla_days": sla_days,
            "published_at": datetime.utcnow(),
        }
        return self.rules[severity]
