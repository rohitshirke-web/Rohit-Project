# Audit Plan Feature Specification

## Overview
Plan audits against control library with phased execution.

## Acceptance Criteria

### AC-02: Create Audit Plan

Create audit with controls mapped from library.

**Given** control library published
**When** creating new audit
**Then** audit state = PLANNED, controls mapped, timeline set

### AC-03: Audit Lifecycle

Audit transitions through phases: PLANNED → IN_PROGRESS → FINDINGS_RECORDED → REMEDIATION_IN_PROGRESS → CLOSED

Each phase has specific actions allowed:
- PLANNED: Add controls, set timeline
- IN_PROGRESS: Record findings
- FINDINGS_RECORDED: Assign remediation owners
- REMEDIATION_IN_PROGRESS: Track remediation progress
- CLOSED: Immutable (no changes allowed)

## Implementation
- AuditModel: Audit entity with state machine
- AuditService: Lifecycle transitions
- AuditRepository: State storage + history
