# Remediation Workflow Feature Specification

## Overview
Manage remediation from evidence upload to approval.

## Acceptance Criteria

### AC-06: Remediation Workflow

Upload evidence and track approval chain.

**Given** finding in AWAITING_REVIEW state
**When** owner uploads evidence
**Then** remediation state = EVIDENCE_UPLOADED

### AC-06a: Approval Chain

Evidence approval requires separate reviewer (owner ≠ reviewer).

- Owner uploads evidence (creates audit log entry)
- Reviewer (assigned by admin) validates evidence
- Reviewer approves → finding state = REMEDIATED
- Reviewer rejects → finding state = RE_OPEN

### AC-07: Evidence Submission

Evidence immutable after approval.

## Implementation
- RemediationModel: Remediation entity
- RemediationService: Approval chain, separation of duties
- RemediationRepository: Evidence tracking
