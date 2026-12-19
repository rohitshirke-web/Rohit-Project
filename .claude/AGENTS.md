# SecureGate Agents & Team Structure

**Table of Contents**: Project-specific agents, their scope, and integration with Claude Harness Engine.

## Harness Foundation Agents (7)

| Agent | Role | Model | Docs |
|-------|------|-------|------|
| Planner | Architecture, specs, dependency graphs | Opus | claude_harness_eng_v1/.claude/agents/planner.md |
| Generator | Code + tests for story groups | Sonnet | claude_harness_eng_v1/.claude/agents/generator.md |
| Evaluator | Runs app, verifies sprint contract | Opus | claude_harness_eng_v1/.claude/agents/evaluator.md |
| Security-Reviewer | OWASP vulnerability scan | Sonnet | claude_harness_eng_v1/.claude/agents/security-reviewer.md |
| UI-Designer | React+Tailwind mockups | Sonnet | claude_harness_eng_v1/.claude/agents/ui-designer.md |
| Test-Engineer | Playwright E2E + test plans | Sonnet | claude_harness_eng_v1/.claude/agents/test-engineer.md |
| Design-Critic | GAN scoring (4 weighted criteria) | Opus | claude_harness_eng_v1/.claude/agents/design-critic.md |

## Project-Specific Agents (SecureGate)

| Agent | Scope | Model | ACs | Status |
|-------|-------|-------|-----|--------|
| **controls-library-agent** | Versioned control framework library | Sonnet | AC-01 | [In Progress] |
| **audit-planner-agent** | Audit state machine & lifecycle | Sonnet | AC-02, AC-03 | [Pending] |
| **finding-recorder-agent** | Finding recording & state transitions | Sonnet | AC-04, AC-07 | [Pending] |
| **sla-engine-agent** | SLA computation with integer-day math | Sonnet | AC-05 | [Pending] |
| **escalation-agent** | Overdue finding tracking & escalation | Sonnet | AC-08 | [Pending] |
| **dashboard-agent** | Compliance dashboards & reporting | Sonnet | AC-09 | [Pending] |

## Project Skills (SecureGate)

| Skill | Purpose | Usage |
|-------|---------|-------|
| `state-machine-validator` | Validate audit & finding transitions | Pre-commit, test generation |
| `sla-evaluator` | Verify SLA math correctness | AC-05 test validation |
| `separation-of-duties-checker` | Check owner ≠ reviewer rule | Architecture tests |
| `finding-immutability-enforcer` | Verify append-only audit trails | Pre-commit gate |

## Execution Plan

### Sprint 1: Backend Scaffolding (Hours 2-8)
**Agents**: Generator spawns 4 backend sub-teams (parallel execution)

1. **controls-library-agent** ← controls-library-agent.md
   - Domain: Framework, ControlLibrary, Control
   - Service: ControlLibraryService (create, publish, retrieve)
   - API: POST/GET frameworks, POST/GET libraries, publish endpoint
   - Tests: AC-01a through AC-01f (6 tests)

2. **audit-planner-agent** ← audit-planner-agent.md
   - Domain: Audit, AuditStateTransition (enum: PLANNED → IN_PROGRESS → ...)
   - Service: AuditService (state machine validation)
   - API: POST/GET audits, state transition endpoints
   - Tests: AC-02a through AC-03f (8 tests)

3. **finding-recorder-agent** ← finding-recorder-agent.md
   - Domain: Finding, FindingStateTransition
   - Service: FindingService (record, transition, validate)
   - API: POST findings, GET findings, state transition endpoints
   - Tests: AC-04a through AC-04d, AC-07a through AC-07e (9 tests)

4. **sla-engine-agent** ← sla-engine-agent.md
   - Domain: SlaRule, SlaRuleHistory
   - Service: SlaEngine (compute_due_date, is_escalated, days_remaining)
   - API: POST/GET SLA rules, publish endpoint
   - Tests: AC-05a through AC-05h (8 tests, edge cases)

### Sprint 2: Frontend & Testing (Hours 8-14)
**Agents**: UI-Designer + Test-Engineer

1. **dashboard-agent** ← dashboard-agent.md
   - React components: ComplianceOverviewDashboard, AuditProgressDashboard, OwnerWorkbench, ReviewerWorkbench
   - API integration: Fetch metrics, filters, exports
   - Tests: AC-09a through AC-09h (Playwright E2E)

2. **remediation-workflow-agent** (implicit)
   - React forms: Evidence upload, approval/rejection
   - Service layer for RemediationService
   - Tests: AC-06a through AC-06d, AC-07b through AC-07f

3. **escalation-agent** ← escalation-agent.md
   - Escalation queue query & notification
   - Dashboard integration (AC-09c)
   - Tests: AC-08 (overdue flagging)

### Sprint 3: QA & CI/CD (Hours 14-18)
- Architecture tests (10+ tests)
- Coverage report
- Security review gate
- CI/CD pipeline

---

**Status**: Phase 1 (Design) complete. Ready for Phase 2 (Backend Scaffolding).

**Next**: Planner decomposes backend stories into tasks. Generator spawns agent teams.
