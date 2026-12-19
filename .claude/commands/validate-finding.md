# /validate-finding

Validate finding state machine, separation of duties, and audit trail integrity.

## Syntax

```
/validate-finding FINDING_ID [--check TYPE] [--verbose]
```

## Check Types

- `state`: Verify valid state transitions (default)
- `duties`: Check separation of duties enforcement
- `evidence`: Validate audit trail completeness
- `all`: Run all checks

## Output

```
✅ Finding #F-001234 Validation Report

State Machine:
  Current: AWAITING_REVIEW (valid)
  History: OPEN (2024-12-10) → AWAITING_REVIEW (2024-12-15)
  ✅ Transitions: Valid

Separation of Duties:
  Owner: john.smith@acme.com (Submitter)
  Reviewer: jane.doe@acme.com (Approver ≠ Owner)
  ✅ Duty Separation: Enforced

Evidence & Audit Trail:
  State changes: 2 entries
  Evidence uploads: 1 file (SHA256: abc123...)
  ✅ Immutability: Verified

SLA Status:
  Created: 2024-12-10 (CRITICAL = 7d deadline)
  Due: 2024-12-17 (3 days remaining)
  ⏱️  Status: ON_TRACK
```

## Integration

Validates finding lifecycle per `src/backend/repositories/finding_repository.py` state machine
