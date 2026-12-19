# Evidence Validator Skill

Validates audit trail completeness, evidence upload integrity, and append-only constraints.

## Validation Rules

1. **Append-Only History**: All changes to findings/remediations logged immutably.
   - Every state transition creates audit log entry
   - Entries never modified or deleted
   - Timestamp, actor, action, rationale captured

2. **Evidence Tracking**:
   - Each evidence upload has metadata (file name, size, hash, uploader, timestamp)
   - Remediation evidence chain complete (uploaded → verified → approved)
   - Evidence immutable after approval

3. **Audit Trail Completeness**:
   - Finding creation logged
   - Each state transition logged
   - Each approval/rejection logged with reviewer rationale
   - Each escalation logged with action taken

## Usage

```bash
/validate-evidence [finding_id]  # Check audit trail
/validate-evidence --remediation [remediation_id]  # Verify evidence chain
/validate-evidence --integrity [audit_id]  # Full audit trail validation
```

## Example Validation

```python
def test_evidence_immutable_after_approval():
    remediation.upload_evidence("evidence.pdf", ...)
    remediation.approve_evidence()  # Approval creates log entry
    
    with pytest.raises(ImmutableEvidenceException):
        remediation.modify_evidence()  # Cannot change approved evidence
    
    # Audit trail shows all actions
    history = get_audit_trail(remediation.id)
    assert len(history) == 2  # Upload + Approve
```

## Integration

- Validates `src/backend/repositories/audit_log_repository.py` immutability
- Checks `src/backend/services/remediation_service.py` evidence chain
- Tests: `tests/unit/test_remediation_service.py` (14 tests)
