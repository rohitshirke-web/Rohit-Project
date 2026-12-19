# Finding State Validator Skill

Enforces finding lifecycle state machine transitions and validates business rules.

## State Machine

```
OPEN → AWAITING_REVIEW → REMEDIATED | RE_OPEN
                            ↓
                       (cycle allowed)
```

## Validation Rules

1. **Valid Transitions**: Only allowed transitions are:
   - OPEN → AWAITING_REVIEW (submit_for_review)
   - AWAITING_REVIEW → REMEDIATED (approve_as_remediated)
   - AWAITING_REVIEW → RE_OPEN (reject_as_reopen)
   - RE_OPEN → AWAITING_REVIEW (submit_for_review again)

2. **Separation of Duties**: 
   - Owner submits findings (OPEN → AWAITING_REVIEW)
   - Reviewer ≠ Owner approves (AWAITING_REVIEW → REMEDIATED)
   - Reviewer rejects if incomplete (AWAITING_REVIEW → RE_OPEN)

3. **Immutability**: 
   - Published findings cannot change severity/control reference
   - Closed audit findings are immutable

## Usage

```bash
/validate-finding [finding_id]  # Check state machine
/validate-finding --duties [audit_id]  # Verify separation of duties
/validate-finding --immutable [control_id]  # Check control immutability
```

## Integration

- Validates `src/backend/services/finding_service.py` state transitions
- Enforces `src/backend/repositories/finding_repository.py` rules
- Architecture test: `tests/architecture/test_layering.py:SeparationOfDutiesTest`
