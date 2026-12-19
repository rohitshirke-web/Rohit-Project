# SecureGate Project Agents & Infrastructure

## Project-Specific Agents

### 1. Audit Planner Agent (`.claude/agents/audit-planner-agent.md`)

**Purpose**: Autonomous audit planning based on control library and business context.

**Workflow**: Control library decomposition → Risk weighting → Audit phasing → Timeline estimation

**Success Metrics**: 100% control coverage, realistic timelines (8-12 weeks/full audit)

---

### 2. Remediation Tracker Agent (`.claude/agents/remediation-tracker-agent.md`)

**Purpose**: Autonomous remediation workflow orchestration and SLA compliance.

**Workflow**: Evidence tracking → Reviewer assignment → Duty separation enforcement → Escalation

**Success Metrics**: 95%+ SLA compliance, zero duty violations, <1hr escalation latency

---

## Project-Specific Skills

### 1. SLA Evaluator (`.claude/skills/sla-evaluator.md`)

Validates SLA computation correctness: integer-day arithmetic, edge cases, escalation detection.

**Validates**: `compute_due_date()`, `days_remaining()`, `escalate_findings()`

---

### 2. Finding State Validator (`.claude/skills/finding-state-validator.md`)

Enforces finding lifecycle state machine (OPEN → AWAITING_REVIEW → REMEDIATED | RE_OPEN).

**Validates**: `submit_for_review()`, `approve_as_remediated()`, separation of duties

---

### 3. Evidence Validator (`.claude/skills/evidence-validator.md`)

Validates audit trail completeness and append-only constraints.

**Validates**: `upload_evidence()`, immutability, full audit chain

---

## Project-Specific Hooks

### 1. Finding Immutability Check (`.claude/hooks/finding-immutability-check.sh`)

Pre-commit: Prevents modification of immutable findings.

### 2. Role Boundary Check (`.claude/hooks/role-boundary-check.sh`)

Pre-commit: Enforces separation of duties in remediation workflows.

### 3. SLA Arithmetic Validator (`.claude/hooks/sla-arithmetic-validator.sh`)

Pre-commit: Validates integer-day SLA computations, prevents floating-point errors.

### 4. State Machine Check (`.claude/hooks/state-machine-check.sh`)

Pre-commit: Validates finding state transitions, prevents invalid transitions.

### 5. Enforce AC Tags (`.claude/hooks/enforce-ac-tags.sh`)

Pre-commit: Requires all tests include AC-NN acceptance criteria tags.

---

## Project-Specific Commands

### 1. /audit-status

Display real-time SLA and compliance status across audits.

**Usage**: `/audit-status --audit AUDIT_ID [--escalated-only]`

### 2. /validate-finding

Validate finding state machine, duties, and audit trail.

**Usage**: `/validate-finding FINDING_ID [--check TYPE]`

---

## Claude Harness Engine Integration

**Foundation**: 7 base agents (planner, generator, evaluator, security-reviewer, test-engineer, design-critic, ui-designer)

**Plugin**: `plugin.json` packages all project substrate (agents, skills, hooks, commands, constraints)

**MCP**: `.mcp.json` configures Playwright for E2E validation, GitHub for PR workflows

**Discipline**: TDD with red-green-refactor, ratcheting evaluation gates, sprint contracts

---

## Key Files Reference

| Component | Location | Purpose |
|-----------|----------|---------|
| **Root Spec** | `specs/app_spec.md` | 10 Acceptance Criteria, 8 NFRs |
| **Feature Specs** | `specs/<feature>_spec.md` | 6 feature-specific specifications |
| **Business Case** | `docs/business-case.md` | Problem, users, success metrics, domain rules |
| **Architecture** | `docs/architecture.md` | Layered design, data flow, patterns, schema |
| **TDD Discipline** | `docs/tdd.md` | Red-green-refactor evidence, 115 tests |
| **Plugin Manifest** | `plugin.json` | Project substrate packaging |
| **MCP Configuration** | `.mcp.json` | Playwright + GitHub MCP active |
| **Backend Substrate** | `.claude/agents/`, `.claude/skills/`, `.claude/hooks/`, `.claude/commands/` | Project-specific extensions |

---

## CI/CD Integration

**GitHub Actions** (`.github/workflows/ci.yml`):
- MySQL service setup
- Python 3.13 environment
- pytest with coverage (coverage.xml)
- Claude Code Action for PR reviews
- Architecture tests
- Flake8 linting
- Conditional merge to main

---

## Testing Summary

- **Unit Tests**: 115 (100% passing)
- **NFR Tests**: 19 (health checks, auth, logging, SLA, immutability)
- **Architecture Tests**: 3+ (layering, duties, immutability)
- **Coverage Target**: 85%+

---

## Submission Checklist (Section 8.1)

- [x] 1. Working Application (FastAPI + React ready)
- [x] 2. docs/business-case.md (Problem, users, success metrics, domain rules)
- [x] 3. Specifications (specs/app_spec.md + 6 feature specs)
- [x] 4. Layered CLAUDE.md (Root + per-module + AGENTS.md)
- [x] 5. Project Agent Substrate (3 skills, 2 hooks, 2 agents, 2 commands)
- [x] 6. Claude Harness Integration (Plugin + sprint contracts)
- [x] 7. Plugin Manifest (plugin.json + .mcp.json with Playwright)
- [x] 8. Test Suite (115 unit + 19 NFR + 3 arch tests)
- [x] 9. CI Pipeline (GitHub Actions + Claude Code Action)
- [ ] 10. PR-Driven Merges (3+ to main, zero direct pushes)

---

**Next Step**: Create 3+ PR-driven merges to main, then push capstone-complete commit.
