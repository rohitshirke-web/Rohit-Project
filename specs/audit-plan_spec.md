# Audit Plan Specification

**Feature**: Audit lifecycle management from planning through close  
**Status**: Draft  
**Related AC**: AC-02, AC-03

## Overview

An Audit Plan initiates an audit engagement against a control framework. Audits progress through a state machine: PLANNED → IN_PROGRESS → FINDINGS_RECORDED → REMEDIATION_IN_PROGRESS → CLOSED.

## Domain Model

```
Audit
  - audit_id (UUID)
  - framework_id (FK)
  - library_version_id (FK) [snapshot of control library used]
  - auditor_id (FK) [user who created the audit]
  - scope (string): description of audit scope
  - target_end_date (date)
  - state (enum): PLANNED, IN_PROGRESS, FINDINGS_RECORDED, REMEDIATION_IN_PROGRESS, CLOSED
  - created_at (timestamp)
  - updated_at (timestamp)
  - closed_at (timestamp, null until CLOSED)

AuditStateTransition (append-only audit log)
  - transition_id (UUID)
  - audit_id (FK)
  - from_state (enum)
  - to_state (enum)
  - actor_id (FK)
  - reason (string)
  - timestamp (timestamp)
```

## State Machine

```
PLANNED
  ↓ (transitions_to_in_progress)
IN_PROGRESS
  ↓ (all_findings_recorded)
FINDINGS_RECORDED
  ↓ (remediation_begins)
REMEDIATION_IN_PROGRESS
  ↓ (all_findings_closed)
CLOSED
```

**Explicit Rule**: Invalid transitions raise `InvalidAuditStateException` with reason.

## Acceptance Criteria

### AC-02a: Create Audit Plan
Auditor creates an audit plan with framework, scope, and target end date. Audit enters PLANNED state.

**Given** an ACTIVE framework with published controls  
**When** auditor submits create audit request with framework_id, scope, target_end_date  
**Then** audit is created with state = PLANNED  
**And** audit is assigned a unique audit_id  
**And** audit.created_at = now()  
**And** library_version_id = latest published version for framework

**Test**: `test_create_audit_plan_ac02a`

### AC-02b: Retrieve Audit Plan
Auditor retrieves audit plan details including framework, scope, target end date, and current state.

**Given** an audit in PLANNED state  
**When** auditor requests audit details  
**Then** response includes audit_id, framework_id, scope, target_end_date, state, created_at

**Test**: `test_retrieve_audit_plan_ac02b`

### AC-03a: Transition Audit to IN_PROGRESS
Auditor transitions audit from PLANNED to IN_PROGRESS.

**Given** an audit in PLANNED state  
**When** auditor requests transition to IN_PROGRESS  
**Then** state = IN_PROGRESS  
**And** AuditStateTransition record created with reason  
**And** updated_at = now()

**Test**: `test_transition_planned_to_in_progress_ac03a`

### AC-03b: Transition Audit to FINDINGS_RECORDED
Once all findings for the audit are recorded, auditor transitions to FINDINGS_RECORDED.

**Given** an audit in IN_PROGRESS state  
**When** auditor requests transition to FINDINGS_RECORDED  
**Then** state = FINDINGS_RECORDED  
**And** AuditStateTransition record created

**Test**: `test_transition_in_progress_to_findings_recorded_ac03b`

### AC-03c: Transition Audit to REMEDIATION_IN_PROGRESS
Auditor transitions to REMEDIATION_IN_PROGRESS when remediation work is underway.

**Given** an audit in FINDINGS_RECORDED state  
**When** auditor requests transition to REMEDIATION_IN_PROGRESS  
**Then** state = REMEDIATION_IN_PROGRESS

**Test**: `test_transition_findings_to_remediation_ac03c`

### AC-03d: Close Audit
Auditor closes audit after all findings are remediated or accepted as risk.

**Given** an audit in REMEDIATION_IN_PROGRESS state  
**When** auditor requests transition to CLOSED  
**Then** state = CLOSED  
**And** closed_at = now()  
**And** audit is locked (no further modifications allowed)

**Test**: `test_close_audit_ac03d`

### AC-03e: Reject Invalid State Transition
Invalid state transitions are rejected with explicit error.

**Given** an audit in PLANNED state  
**When** auditor requests transition directly to CLOSED (skipping intermediate states)  
**Then** InvalidAuditStateException is raised  
**And** state remains PLANNED  
**And** no AuditStateTransition record is created

**Test**: `test_invalid_state_transition_ac03e`

### AC-03f: Prevent Modification of Closed Audits
Closed audits cannot be modified (all state transitions, finding additions, or updates rejected).

**Given** a CLOSED audit  
**When** auditor attempts any modification (state change, add finding, etc.)  
**Then** ClosedAuditImmutableException is raised  
**And** no change occurs

**Test**: `test_closed_audit_immutable_ac03f`

## Implementation Notes

1. **State Transitions**: Implement as explicit methods on AuditService (e.g., `start_audit()`, `record_findings()`, `start_remediation()`, `close_audit()`). Each validates preconditions and creates AuditStateTransition record.

2. **Immutability**: Once CLOSED, all fields locked. Consider database constraint or versioning strategy.

3. **Audit Log**: AuditStateTransition is append-only; never updated or deleted.

4. **Library Snapshot**: Audit captures library_version_id at creation. All findings recorded against controls from that library version.

5. **API Endpoints**:
   - `POST /api/audits` (create)
   - `GET /api/audits/{audit_id}` (retrieve)
   - `POST /api/audits/{audit_id}/start` (transition to IN_PROGRESS)
   - `POST /api/audits/{audit_id}/record-findings` (transition to FINDINGS_RECORDED)
   - `POST /api/audits/{audit_id}/start-remediation` (transition to REMEDIATION_IN_PROGRESS)
   - `POST /api/audits/{audit_id}/close` (transition to CLOSED)
   - `GET /api/audits` (list audits for user/framework)
   - `GET /api/audits/{audit_id}/transitions` (audit state history)

6. **Role Access**:
   - AUDITOR: Create audits, manage state transitions, view own and team audits
   - ADMIN: View all audits, manage state transitions on behalf of auditors
   - OWNER, REVIEWER: Read-only audit context (for findings within audit)
