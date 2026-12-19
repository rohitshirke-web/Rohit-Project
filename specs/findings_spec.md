# Findings Specification

**Feature**: Recording and managing audit findings against controls  
**Status**: Draft  
**Related AC**: AC-04, AC-07

## Overview

Findings are records of control exceptions discovered during audits. Each finding is assigned to a remediation owner, linked to a control, and progresses through a state machine: OPEN → AWAITING_REVIEW → REMEDIATED | RE_OPEN (loop back to OPEN).

## Domain Model

```
Finding
  - finding_id (UUID)
  - audit_id (FK)
  - control_id (FK) [from audit's library version]
  - severity (enum): CRITICAL, HIGH, MEDIUM, LOW
  - description (text)
  - evidence_reference (string): reference to uploaded evidence
  - owner_id (FK) [assigned remediation owner]
  - state (enum): OPEN, AWAITING_REVIEW, REMEDIATED, RE_OPEN
  - due_date (date) [computed from severity SLA; set at creation]
  - created_at (timestamp)
  - created_by (FK) [auditor who recorded finding]

FindingStateTransition (append-only)
  - transition_id (UUID)
  - finding_id (FK)
  - from_state (enum)
  - to_state (enum)
  - actor_id (FK)
  - comment (text)
  - timestamp (timestamp)
  - evidence_reference (string, optional)
```

## State Machine

```
OPEN (created by auditor)
  ↓ (owner uploads evidence)
AWAITING_REVIEW
  ↓ (reviewer approves)
REMEDIATED (closed, finding done)

OPEN ↔ RE_OPEN (reviewer sends back to auditor)
  ↓ (loop: more evidence uploaded)
AWAITING_REVIEW
```

## Acceptance Criteria

### AC-04a: Record Finding Against Control
Auditor records finding with control reference, severity, description, and evidence reference.

**Given** an audit in IN_PROGRESS state  
**When** auditor submits finding with control_id, severity, description, evidence_reference  
**Then** finding is created with state = OPEN  
**And** finding_id is assigned (UUID)  
**And** owner_id is set (assigned by auditor)  
**And** due_date is computed from severity SLA  
**And** created_at = now()

**Test**: `test_record_finding_ac04a`

### AC-04b: Link Finding to Audit and Control
Finding is linked to audit and control from audit's library version.

**Given** an audit in IN_PROGRESS state  
**When** auditor records a finding for a control  
**Then** finding.audit_id = audit_id  
**And** finding.control_id references control from audit.library_version_id  
**And** control immutability is preserved (finding does not modify control)

**Test**: `test_finding_linked_to_audit_control_ac04b`

### AC-04c: Assign Owner to Finding
Auditor assigns remediation owner to finding. Owner receives notification and can view assigned findings.

**Given** a finding created in OPEN state  
**When** finding is recorded with owner_id  
**Then** owner_id is set  
**And** owner can query findings assigned to them (role-scoped query)

**Test**: `test_assign_owner_to_finding_ac04c`

### AC-04d: Record Evidence Reference
Finding captures evidence reference (file metadata; storage is stubbed).

**Given** a finding  
**When** finding is created with evidence_reference  
**Then** evidence_reference is stored  
**And** evidence metadata can be retrieved (file_id, file_name, file_size, uploaded_at)

**Test**: `test_record_evidence_reference_ac04d`

### AC-07a: Move Finding to AWAITING_REVIEW
Owner uploads remediation evidence and moves finding to AWAITING_REVIEW.

**Given** a finding in OPEN state assigned to owner  
**When** owner uploads evidence and transitions to AWAITING_REVIEW  
**Then** state = AWAITING_REVIEW  
**And** FindingStateTransition record created with new evidence_reference  
**And** reviewer is notified (stubbed)

**Test**: `test_move_finding_to_awaiting_review_ac07a`

### AC-07b: Approve Finding as REMEDIATED
Reviewer approves finding; finding transitions to REMEDIATED.

**Given** a finding in AWAITING_REVIEW state  
**When** reviewer (not the owner) marks finding as REMEDIATED with comment  
**Then** state = REMEDIATED  
**And** FindingStateTransition record created with comment  
**And** timestamp = now()  
**And** actor_id = reviewer_id

**Test**: `test_approve_finding_as_remediated_ac07b`

### AC-07c: Reject Finding (RE_OPEN)
Reviewer rejects finding; finding transitions to RE_OPEN with comment.

**Given** a finding in AWAITING_REVIEW state  
**When** reviewer marks finding as RE_OPEN with comment  
**Then** state = RE_OPEN  
**And** comment is captured in FindingStateTransition  
**And** owner is notified (stubbed)  
**And** owner can then reopen and submit updated evidence

**Test**: `test_reject_finding_as_reopen_ac07c`

### AC-07d: Separation of Duties - Owner Cannot Approve Own Finding
Finding owner cannot approve their own remediation.

**Given** a finding in AWAITING_REVIEW state with owner_id = X  
**When** user X (the owner) attempts to approve finding as REMEDIATED  
**Then** SeparationOfDutiesViolationException is raised  
**And** state remains AWAITING_REVIEW  
**And** transition is not recorded

**Test**: `test_separation_of_duties_owner_cannot_approve_ac07d`

### AC-07e: Transition History is Append-Only
All finding state transitions are logged immutably; no deletion or modification.

**Given** a finding with multiple state transitions  
**When** retrieving finding transition history  
**Then** all transitions are listed in chronological order  
**And** each transition shows from_state, to_state, actor_id, comment, timestamp  
**And** no transition can be edited or deleted

**Test**: `test_transition_history_append_only_ac07e`

## Implementation Notes

1. **Due Date Computation**: Delegate to SLA Engine. When finding is created, call SlaEngine.compute_due_date(severity, created_at) → due_date.

2. **State Transitions**: Implement as explicit methods on FindingService:
   - `record_finding()` → state = OPEN, due_date computed
   - `submit_for_review()` → state = AWAITING_REVIEW
   - `approve_as_remediated()` → state = REMEDIATED
   - `reject_as_reopen()` → state = RE_OPEN (re-opens to OPEN state)

3. **Separation of Duties**: Check `actor_id != finding.owner_id` before allowing approval transitions. Raise exception if violated.

4. **Evidence Stubbing**: Evidence storage is stubbed; only metadata captured (file_id, file_name, file_size, uploaded_at). Real S3/Blob integration out of scope.

5. **API Endpoints**:
   - `POST /api/findings` (record finding)
   - `GET /api/findings/{finding_id}` (retrieve)
   - `GET /api/audits/{audit_id}/findings` (list findings for audit)
   - `GET /api/findings?owner_id=X` (owner sees assigned findings)
   - `POST /api/findings/{finding_id}/submit-review` (move to AWAITING_REVIEW)
   - `POST /api/findings/{finding_id}/approve` (reviewer approves)
   - `POST /api/findings/{finding_id}/reject` (reviewer rejects)
   - `GET /api/findings/{finding_id}/transitions` (audit trail)

6. **Role Access**:
   - AUDITOR: Create findings, view findings for own audits
   - OWNER: View assigned findings, upload evidence, submit for review
   - REVIEWER: Review findings assigned to them, approve/reject
   - ADMIN: View all findings, override transitions (if needed)

7. **Database Constraints**:
   - finding.state must be one of OPEN, AWAITING_REVIEW, REMEDIATED, RE_OPEN
   - finding.severity must be one of CRITICAL, HIGH, MEDIUM, LOW
   - finding.owner_id cannot be null after creation
   - FindingStateTransition.timestamp must be non-null and immutable
