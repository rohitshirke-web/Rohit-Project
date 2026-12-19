# SLA Engine Feature Specification

## Overview
SLA tracking with integer-day arithmetic and escalation.

## Acceptance Criteria

### AC-05: SLA Computation

Compute due dates based on severity (integer days only).

**Given** finding with severity
**When** computing due date
**Then** due_date = created_date + severity_days (integer arithmetic)

Severity rules:
- CRITICAL: 7 days
- HIGH: 30 days
- MEDIUM: 60 days
- LOW: 90 days

### AC-05a: Edge Cases

Integer arithmetic handles:
- Leap years (Feb 28 → Mar 10 on non-leap, Feb 28 → Mar 6 on leap)
- Month boundaries (Jan 31 + 7 = Feb 7)
- Year transitions (Dec 24 + 7 = Jan 1)

## Implementation
- SLAService: compute_due_date(), days_remaining(), is_escalated()
- Integer day validation in tests (20+ test cases)
