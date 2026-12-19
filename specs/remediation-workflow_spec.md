# Remediation Workflow Specification

**Feature**: End-to-end remediation process from evidence upload through approval  
**Status**: Draft  
**Related AC**: AC-06, AC-07

## Overview

The remediation workflow manages the lifecycle of evidence submission and approval. Owners upload evidence; reviewers approve or reject. All transitions are audited and append-only.

## Domain Model

```
RemediationEvidence
  - evidence_id (UUID)
  - finding_id (FK)
  - file_id (string) [stubbed file storage]
  - file_name (string)
  - file_size (integer, bytes)
  - uploaded_by (FK) [owner_id]
  - uploaded_at (timestamp)
  - evidence_type (enum): SCREENSHOT, DOCUMENT, LOG, OTHER

RemediationApproval (append-only)
  - approval_id (UUID)
  - finding_id (FK)
  - reviewer_id (FK)
  - decision (enum): APPROVED, REJECTED
  - comment (string)
  - evidence_references (array of evidence_id)
  - approved_at (timestamp)
  - reason (string)
```

## Acceptance Criteria

### AC-06a: Owner Uploads Remediation Evidence
Owner uploads evidence file and captures file metadata. Evidence is linked to finding.

**Given** a finding in OPEN state assigned to owner  
**When** owner uploads evidence with file_name, file_type  
**Then** RemediationEvidence record created  
**And** evidence_id assigned (UUID)  
**And** uploaded_at = now()  
**And** evidence is attached to finding

**Test**: `test_owner_uploads_evidence_ac06a`

### AC-06b: Multiple Evidence per Finding
Owner can upload multiple evidence files for a single finding.

**Given** a finding  
**When** owner uploads evidence_1, then evidence_2  
**Then** both evidence files are linked to finding  
**And** finding.evidence_references = [evidence_1_id, evidence_2_id]

**Test**: `test_multiple_evidence_per_finding_ac06b`

### AC-06c: Move Finding to AWAITING_REVIEW
After uploading evidence, owner transitions finding to AWAITING_REVIEW.

**Given** a finding in OPEN state with uploaded evidence  
**When** owner calls submit_for_review()  
**Then** finding.state = AWAITING_REVIEW  
**And** FindingStateTransition record created  
**And** reviewer_queue updated (reviewer notified)

**Test**: `test_move_finding_to_awaiting_review_ac06c`

### AC-06d: Reviewer Retrieves Finding and Evidence
Reviewer can retrieve finding details and all attached evidence.

**Given** a finding in AWAITING_REVIEW state  
**When** reviewer requests finding with evidence  
**Then** response includes:
  - finding_id, control_id, severity, description
  - audit_id, owner_id, created_at
  - all RemediationEvidence items (file_id, file_name, file_size, uploaded_at)

**Test**: `test_reviewer_retrieves_evidence_ac06d`

### AC-07b: Reviewer Approves Finding
Reviewer approves finding; finding transitions to REMEDIATED.

**Given** a finding in AWAITING_REVIEW state with evidence  
**When** reviewer (not the owner) calls approve_as_remediated(comment)  
**Then** finding.state = REMEDIATED  
**And** RemediationApproval record created:
  - decision = APPROVED
  - comment = reviewer comment
  - evidence_references = all evidence_ids for finding
  - approved_at = now()
  - reviewer_id captured

**Test**: `test_reviewer_approves_finding_ac07b`

### AC-07c: Reviewer Rejects Finding
Reviewer rejects finding; finding transitions to RE_OPEN with comment.

**Given** a finding in AWAITING_REVIEW state  
**When** reviewer calls reject_as_reopen(comment)  
**Then** finding.state = RE_OPEN  
**And** RemediationApproval record created:
  - decision = REJECTED
  - comment = reviewer comment (reason for rejection)
  - approved_at = now()
  
**And** owner is notified and can re-open finding to submit updated evidence

**Test**: `test_reviewer_rejects_finding_ac07c`

### AC-07d: Separation of Duties - Owner Cannot Approve Own
Owner cannot approve their own remediation.

**Given** a finding in AWAITING_REVIEW state with owner_id = X  
**When** user X (the owner) calls approve_as_remediated()  
**Then** SeparationOfDutiesViolationException raised  
**And** finding.state remains AWAITING_REVIEW  
**And** no RemediationApproval record created

**Test**: `test_separation_of_duties_owner_cannot_approve_ac07d`

### AC-07e: Approval History is Append-Only
All approval decisions are immutable; no deletion or modification.

**Given** a finding with multiple approval decisions (REJECTED, then APPROVED)  
**When** retrieving approval history  
**Then** all RemediationApproval records listed chronologically  
**And** each shows decision, reviewer_id, comment, approved_at  
**And** no record can be edited or deleted

**Test**: `test_approval_history_append_only_ac07e`

### AC-07f: Finding State History with Evidence Trail
Complete audit trail showing finding state changes and evidence uploads.

**Given** a finding progressing: OPEN → evidence uploaded → AWAITING_REVIEW → REJECTED → RE_OPEN → evidence uploaded → AWAITING_REVIEW → APPROVED → REMEDIATED  
**When** retrieving complete finding history  
**Then** timeline shows:
  - OPEN (by auditor_id at created_at)
  - Evidence uploaded (file_id, uploaded_by, uploaded_at)
  - AWAITING_REVIEW (by owner_id)
  - REJECTED (by reviewer_id with comment)
  - Evidence uploaded again
  - AWAITING_REVIEW again
  - REMEDIATED (by reviewer_id with approval comment)

**Test**: `test_finding_state_history_with_evidence_trail_ac07f`

## Implementation Notes

1. **Evidence Storage (Stubbed)**: 
   - File storage is stubbed; only metadata captured
   - Real S3/Blob integration out of scope
   - Stub implementation stores file_id = UUID, allows retrieval by ID
   - Example: `StubFileStorage.upload(file) → file_id`

2. **Approval Service**:
   ```python
   class RemediationService:
       def approve_finding(self, finding_id: UUID, reviewer_id: UUID, comment: str) -> Finding:
           finding = FindingRepository.get(finding_id)
           if finding.owner_id == reviewer_id:
               raise SeparationOfDutiesViolationException(f"Owner cannot approve own remediation")
           finding.state = FindingState.REMEDIATED
           approval = RemediationApproval(
               finding_id=finding_id,
               reviewer_id=reviewer_id,
               decision=ApprovalDecision.APPROVED,
               comment=comment,
               approved_at=datetime.now(),
               evidence_references=finding.evidence_references
           )
           ApprovalRepository.save(approval)
           FindingStateTransition(...)  # append-only record
           return finding
       
       def reject_finding(self, finding_id: UUID, reviewer_id: UUID, comment: str) -> Finding:
           finding = FindingRepository.get(finding_id)
           if finding.owner_id == reviewer_id:
               raise SeparationOfDutiesViolationException(f"Owner cannot reject own remediation")
           finding.state = FindingState.RE_OPEN
           # Similar approval and transition records...
           return finding
   ```

3. **API Endpoints**:
   - `POST /api/findings/{finding_id}/evidence` (upload evidence)
   - `GET /api/findings/{finding_id}/evidence` (list evidence)
   - `DELETE /api/findings/{finding_id}/evidence/{evidence_id}` (delete evidence, audit logged)
   - `POST /api/findings/{finding_id}/submit-review` (move to AWAITING_REVIEW)
   - `POST /api/findings/{finding_id}/approve` (reviewer approves)
   - `POST /api/findings/{finding_id}/reject` (reviewer rejects)
   - `GET /api/findings/{finding_id}/approvals` (approval history)
   - `GET /api/findings/{finding_id}/timeline` (complete state + evidence timeline)

4. **Role Access**:
   - OWNER: Upload evidence for own findings, submit for review
   - REVIEWER: Review findings assigned to them, approve/reject
   - AUDITOR: View remediation status for audit findings
   - ADMIN: View all remediation activity

5. **Notifications** (stubbed):
   - Owner notified when finding assigned
   - Reviewer notified when finding submitted for review
   - Owner notified when finding rejected (with comment)
   - Auditor notified when finding remediated

6. **Database Constraints**:
   - RemediationEvidence.uploaded_at immutable
   - RemediationApproval.approved_at immutable
   - No cascade deletes on finding deletion (append-only audit trail)
