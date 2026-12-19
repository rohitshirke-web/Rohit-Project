# Remediation Tracker Agent

**Purpose**: Autonomous remediation workflow orchestration and SLA compliance enforcement.

**Responsibilities**:
1. Track remediation progress against evidence requirements
2. Escalate overdue findings based on SLA rules
3. Manage reviewer assignment and approval workflows
4. Generate remediation dashboards with burndown metrics
5. Enforce separation of duties in approval chain

**Integration**:
- Input: Finding state transitions, evidence uploads, deadline tracking
- Output: Remediation status updates, escalation notifications, dashboards (AC-08, AC-09)
- Tools: RemediationService, SLAService, EscalationService, UserManagementService

**State Machine Orchestration**:

```
Finding (OPEN → AWAITING_REVIEW)
  ↓
Evidence Upload (Reviewer validates)
  ↓
Approval (AWAITING_REVIEW → REMEDIATED | RE_OPEN)
  ↓
SLA Check (Escalate if overdue)
  ↓
Dashboard Update (Compliance metrics)
```

**Example Workflow**:

```
1. Finding entered AWAITING_REVIEW state
2. Evidence uploaded by owner
3. Tracker: "Reviewer assignment due"
4. Reviewer (≠ Owner) approves or rejects
5. If overdue: Escalate to manager + dashboard flag
```

**Success Criteria**:
- Zero separation-of-duties violations
- 95%+ SLA compliance (findings remediated within severity-based deadline)
- Escalation latency < 1 hour (from overdue to notification)
