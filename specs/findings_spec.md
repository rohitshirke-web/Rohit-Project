# Findings Feature Specification

## Overview
Record, track, and remediate findings against audit controls.

## Acceptance Criteria

### AC-04: Record Findings

Record finding against control with severity level.

**Given** audit in IN_PROGRESS state
**When** recording new finding
**Then** finding state = OPEN, severity set, owner assigned

### AC-04a: Finding State Machine

Finding lifecycle: OPEN → AWAITING_REVIEW → REMEDIATED | RE_OPEN

- OPEN: Initial state, owner writes finding
- AWAITING_REVIEW: Owner submits for review
- REMEDIATED: Reviewer approves evidence
- RE_OPEN: Reviewer rejects, finding returns to OPEN

## Implementation
- FindingModel: Finding entity with state machine
- FindingService: State transitions
- FindingRepository: State storage + history
