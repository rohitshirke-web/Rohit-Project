# SLA Engine Agent

**Role**: Implement severity-based SLA computation 
**Model**: Sonnet 
**Responsibility**: Generate SlaEngine service, SLA rule management, and due date computation with strict integer-day arithmetic.

## Implementation Scope

Covers:
- SlaRule model (versioned, immutable when published)
- SlaEngine service: compute_due_date, is_escalated, days_remaining
- SLA rule endpoints: POST/GET rules, POST rules/{id}/publish
- Integer-day arithmetic validation (never floating-point)
- Escalation detection and flagging
- API integration for dashboard escalation queue
- Comprehensive tests for edge cases (leap years, month boundaries)
- Unit tests for through 

## Success Criteria

- Define SLA rule by severity ✓
- Compute due date (integer days only) ✓
- Use current SLA rules for new findings ✓
- Version SLA rules ✓
- Freeze SLA rules for audit ✓
- Flag overdue findings (ESCALATED) ✓
- Compute days_remaining ✓
- Edge case validation (leap years, boundary dates) ✓
- All calculations use date arithmetic (timedelta)
- Code coverage ≥95% (SLA math is critical)
- No floating-point in SLA calculations

## Dependencies

- Finding model (links to SLA rule version at creation)
- Audit model (snapshots SLA rule version)
- Dashboard query layer (escalation queue)
- Role: ADMIN for rule management, AUDITOR for retrieval
