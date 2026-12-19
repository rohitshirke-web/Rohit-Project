# /audit-status

Display real-time compliance and SLA status across all active audits.

## Syntax

```
/audit-status [--audit AUDIT_ID] [--group FRAMEWORK] [--escalated-only]
```

## Options

- `--audit AUDIT_ID`: Show single audit status (default: all)
- `--group FRAMEWORK`: Filter by framework (ISO27001, SOX, SOC2, etc.)
- `--escalated-only`: Show only escalated/overdue findings

## Output

```
╔══════════════════════════════════════════════════════════╗
║ SecureGate Audit Status Dashboard                        ║
╠══════════════════════════════════════════════════════════╣
║ Audit: ISO 27001 Q4 Assessment                           ║
║ Status: IN_PROGRESS (45/180 controls assessed)           ║
║                                                          ║
║ ⏱️  SLA Summary:                                          ║
║   CRITICAL: 2 findings, 0 overdue (7d deadline)          ║
║   HIGH:     8 findings, 1 overdue (30d deadline)         ║
║   MEDIUM:   15 findings, 3 overdue (60d deadline)        ║
║   LOW:      12 findings, 0 overdue (90d deadline)        ║
║                                                          ║
║ 🚨 Escalated: 4 findings (1 hour+ overdue)              ║
║ ✅ Remediated: 23 findings (95% SLA compliance)         ║
╚══════════════════════════════════════════════════════════╝
```

## Integration

Runs `src/backend/services/dashboard_service.py:compliance_summary()` and `escalate_findings()`
