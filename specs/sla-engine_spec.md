# SLA Engine Specification

**Feature**: Severity-based SLA computation and overdue tracking  
**Status**: Draft  
**Related AC**: AC-05, AC-08, NFR-01

## Overview

The SLA Engine computes due dates for findings based on severity and creation timestamp. It enforces integer-day arithmetic and identifies overdue findings for escalation.

## Domain Model

```
SlaRule (versioned)
  - rule_id (UUID)
  - version (integer): 1, 2, 3... (immutable once published)
  - severity (enum): CRITICAL, HIGH, MEDIUM, LOW
  - sla_days (integer): number of business or calendar days
  - published_at (timestamp, null while draft)
  - created_at (timestamp)
  - created_by (FK)

SlaRuleHistory (append-only)
  - history_id (UUID)
  - rule_id (FK)
  - version (integer)
  - severity (enum)
  - sla_days (integer)
  - published_at (timestamp)
  - reason (string)
```

## Acceptance Criteria

### AC-05a: Define SLA Rule by Severity
Admin defines SLA rules per severity (CRITICAL, HIGH, MEDIUM, LOW).

**Given** admin user  
**When** admin creates SLA rule with severity and sla_days  
**Then** rule is created with rule_id  
**And** rule.version = 1  
**And** rule.published_at = null (draft)

**Default Rules** (seed data):
- CRITICAL: 7 days
- HIGH: 30 days
- MEDIUM: 60 days
- LOW: 90 days

**Test**: `test_define_sla_rule_ac05a`

### AC-05b: Compute Due Date from Severity
When a finding is created, SlaEngine computes due_date as created_at + sla_days.

**Given** a finding with severity = HIGH and created_at = 2024-01-01  
**When** SlaEngine.compute_due_date(severity, created_at) is called  
**Then** due_date = 2024-01-31 (30 days later)

**Integer Day Arithmetic**: 
- Calculation: due_date = date_add(created_at, sla_days)
- Never floating-point
- Uses calendar days (not business days) for MVP

**Test**: `test_compute_due_date_severity_critical_ac05b`

### AC-05c: Use Current SLA Rules for New Findings
New findings use the current (latest published) SLA rules at the time of creation.

**Given** published SLA rules (CRITICAL=7, HIGH=30)  
**And** admin updates rules to (CRITICAL=10, HIGH=45), publishes  
**When** new finding with severity CRITICAL is created  
**Then** due_date computed using 10 days (current rule)  
**And** previous findings with 7-day SLA remain unchanged

**Test**: `test_new_finding_uses_current_sla_ac05c`

### AC-05d: Version SLA Rules
SLA rules are versioned. When updated, new version is created; previous versions remain immutable.

**Given** published SLA rule version 1  
**When** admin updates SLA days for CRITICAL (7 → 10)  
**Then** new version 2 is created with sla_days = 10  
**And** version 1 remains unchanged  
**And** SlaRuleHistory record created with reason

**Test**: `test_version_sla_rules_ac05d`

### AC-05e: Freeze SLA Rules for Audit
When an audit is created, SLA rules are captured (snapshot). Findings within that audit use the captured rules.

**Given** published SLA rules (CRITICAL=7)  
**And** audit created with sla_rule_version_id = 1  
**When** finding is recorded in audit  
**Then** finding.due_date computed using SLA version 1 (7 days)  
**And** even if SLA rules change to version 2 (10 days), existing finding uses version 1

**Test**: `test_freeze_sla_rules_for_audit_ac05e`

### AC-05f: Flag Overdue Findings
Findings where now() > due_date are flagged as ESCALATED.

**Given** a finding with due_date = 2024-01-10 and current date = 2024-01-15  
**When** checking finding status  
**Then** finding.is_escalated = true  
**And** finding is included in escalation queue

**Escalation Logic**:
```
is_escalated = (now() > due_date) && (state != REMEDIATED)
```

**Test**: `test_flag_overdue_finding_ac05f`

### AC-05g: Compute Days Remaining
API provides days_remaining for each finding.

**Given** a finding with due_date = 2024-01-31 and current date = 2024-01-25  
**When** retrieving finding details  
**Then** response includes days_remaining = 6

**Calculation**:
```
days_remaining = max(0, (due_date - now()).days)
```

**Test**: `test_compute_days_remaining_ac05g`

### AC-05h: Edge Case - Due Date on Creation Day
If created_at is 2024-01-01 and sla_days = 7, due_date should be 2024-01-08 (not 2024-01-07).

**Given** created_at = 2024-01-01 (Tuesday) and sla_days = 7  
**When** computing due_date  
**Then** due_date = 2024-01-08 (Tuesday)

**Formula**: `due_date = created_at.date() + timedelta(days=sla_days)`

**Test**: `test_sla_edge_case_due_date_calculation_ac05h`

## Implementation Notes

1. **Integer Day Arithmetic**: Use date arithmetic libraries (Python's `datetime.timedelta`). Never use floating-point seconds or time components for SLA calculations.

2. **SlaEngine Service**: Implement as stateless service:
   ```python
   class SlaEngine:
       def compute_due_date(self, severity: Severity, created_at: datetime) -> date:
           rule = SlaRuleRepository.get_current_rule(severity)
           return (created_at + timedelta(days=rule.sla_days)).date()
       
       def is_escalated(self, finding: Finding) -> bool:
           return (datetime.now().date() > finding.due_date) and (finding.state != FindingState.REMEDIATED)
       
       def days_remaining(self, finding: Finding) -> int:
           delta = (finding.due_date - datetime.now().date()).days
           return max(0, delta)
   ```

3. **SLA Rule Immutability**: Once published_at is set, rule cannot be edited. Create new version instead.

4. **Escalation Job**: Background job or on-demand query to identify ESCALATED findings:
   ```python
   escalated_findings = Finding.query(
       is_escalated=True,
       state__ne=FindingState.REMEDIATED
   )
   ```

5. **API Endpoints**:
   - `POST /api/sla-rules` (create draft rule)
   - `GET /api/sla-rules` (list current rules)
   - `POST /api/sla-rules/{rule_id}/publish` (publish rule)
   - `GET /api/sla-rules/{rule_id}/versions` (view all versions)
   - `GET /api/findings?escalated=true` (escalation queue)
   - `GET /api/findings/{finding_id}` → includes `is_escalated`, `days_remaining`

6. **Role Access**:
   - ADMIN: Create/edit/publish SLA rules
   - AUDITOR: View SLA rules, see findings with days_remaining
   - OWNER, REVIEWER: View SLA context for assigned findings

7. **Testing Strategy**:
   - Unit tests for date arithmetic edge cases (leap years, month boundaries)
   - Integration tests for audit-scoped SLA rule snapshots
   - Regression tests for escalation queue accuracy
