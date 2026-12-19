# Dashboards Feature Specification

## Overview
Real-time compliance and remediation dashboards.

## Acceptance Criteria

### AC-08: Escalation Workflow

Escalate overdue findings and notify stakeholders.

**Given** finding past SLA deadline
**When** escalation triggered
**Then** manager notified, finding flagged, escalation log created

### AC-09: Compliance Dashboards

Display audit status, remediation progress, SLA compliance.

**Dashboard Metrics**:
- Findings by state (OPEN, AWAITING_REVIEW, REMEDIATED)
- Findings by severity (CRITICAL, HIGH, MEDIUM, LOW)
- SLA compliance percentage
- Remediation burndown chart
- Control framework coverage

## Implementation
- DashboardService: Metrics aggregation
- EscalationService: Escalation workflow
- DashboardRepository: Metrics caching
