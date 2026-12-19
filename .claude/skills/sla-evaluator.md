# SLA Evaluator Skill

Validates SLA computation correctness against audit findings and severity rules.

## Validation Rules

1. **Integer Day Arithmetic**: All SLA due dates computed using integer days only (no floating-point).
   - CRITICAL: 7 days
   - HIGH: 30 days
   - MEDIUM: 60 days
   - LOW: 90 days

2. **Date Boundaries**: Edge case validation for month/year boundaries, leap years, DST transitions.

3. **Escalation Detection**: Identify overdue findings and validate escalation state transitions.

## Usage

```bash
/sla-evaluate [finding_id]  # Check single finding SLA
/sla-evaluate --audit [audit_id]  # Validate all findings in audit
/sla-evaluate --report  # Generate SLA compliance report
```

## Example Test

```python
def test_sla_leap_year_boundary():
    # Feb 28 → Mar 10 (CRITICAL = 7 days)
    due = compute_due_date(
        created=datetime(2024, 2, 28),
        severity=Severity.CRITICAL
    )
    assert due == datetime(2024, 3, 6)  # 7 days exactly
```

## Integration

- Validates `src/backend/services/sla_service.py:compute_due_date()`
- Checks `src/backend/services/escalation_service.py` state transitions
- Tests run via `/code-review` at high effort
