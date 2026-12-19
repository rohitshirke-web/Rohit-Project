# Backend Architecture (src/backend/)

## Layered Architecture

```
Controllers (FastAPI routes)
  ↓
Services (Business logic, state machines)
  ↓
Repositories (Database access, append-only audit log)
  ↓
Domain (Entities, value objects, business rules)
  ↓
Infrastructure (Auth, logging, health checks)
  ↓
Database (MySQL via SQLAlchemy ORM)
```

## Layer Contracts

### Controllers (`src/backend/controllers/`)

**Responsibility**: HTTP route handlers, request validation, response serialization.

**Constraints**:
- Do NOT import repositories directly
- Call only services
- No business logic (pure routing)
- Validate input, format output

**Files**:
- `audit_controller.py`: POST/GET/PUT audits (AC-02, AC-03)
- `finding_controller.py`: Finding CRUD + state transitions (AC-04, AC-05)
- `remediation_controller.py`: Remediation workflows (AC-06, AC-07)
- `dashboard_controller.py`: Compliance dashboards (AC-08, AC-09)
- `user_controller.py`: User management + RBAC (AC-10)

---

### Services (`src/backend/services/`)

**Responsibility**: Business logic, state machines, workflows, SLA computation.

**Constraints**:
- Import repositories and domain only
- Do NOT import controllers
- Enforce business rules (state machines, separation of duties, SLA arithmetic)
- Transaction management here

**Files** (10 services, ~3,200 LOC):
- `audit_service.py`: Audit lifecycle state machine
- `control_library_service.py`: Control library versioning + immutability
- `finding_service.py`: Finding state machine + submission workflow
- `remediation_service.py`: Remediation workflow + evidence tracking
- `sla_service.py`: SLA computation (integer days, severity rules)
- `escalation_service.py`: Escalation workflow + notifications
- `dashboard_service.py`: Compliance metrics aggregation
- `user_management_service.py`: RBAC + user lifecycle
- `auth_service.py`: Authentication + authorization
- `audit_log_service.py`: Append-only audit trail logging

---

### Repositories (`src/backend/repositories/`)

**Responsibility**: Database access, query logic, append-only constraints.

**Constraints**:
- Do NOT import services
- Call domain constructors only (never services)
- Enforce immutability at DB level
- No business logic (pure data access)

**Files**:
- `audit_repository.py`: Audit state management
- `finding_repository.py`: Finding CRUD + state transitions (enforces state machine)
- `remediation_repository.py`: Remediation workflow tracking
- `control_library_repository.py`: Control versioning
- `audit_log_repository.py`: Append-only audit trail
- `user_repository.py`: User CRUD + role assignment

---

### Domain (`src/backend/domain/`)

**Responsibility**: Business entities, value objects, exceptions, enums.

**Constraints**:
- Zero imports from other layers (domain isolated)
- Validation logic here (not in services)
- Immutable value objects (AuditState, FindingState, SeverityLevel)
- Business exceptions (SeparationOfDutiesViolation, StateTransitionInvalid, etc.)

**Files**:
- `audit.py`: Audit entity + state machine (PLANNED → IN_PROGRESS → FINDINGS_RECORDED → REMEDIATION_IN_PROGRESS → CLOSED)
- `finding.py`: Finding entity + state machine (OPEN → AWAITING_REVIEW → REMEDIATED | RE_OPEN)
- `remediation.py`: Remediation entity + workflow
- `user.py`: User entity + roles (ADMIN, AUDITOR, OWNER, REVIEWER)
- `control.py`: Control entity + versioning
- `exceptions.py`: 15+ domain exceptions (ClosedAuditImmutableException, SeparationOfDutiesViolationException, etc.)
- `enums.py`: AuditState, FindingState, Severity, Role enums

---

### Infrastructure (`src/backend/infrastructure/`)

**Responsibility**: Cross-cutting concerns (auth, logging, health checks).

**Constraints**:
- No business logic
- Pure utility/middleware functions
- Reusable across services

**Files**:
- `auth.py`: Authentication middleware, role-based decorators (require_auth, require_role)
- `logging.py`: Structured JSON logging, sensitive data masking (IPs, credentials, DB URLs)
- `health.py`: Health check endpoint, uptime tracking
- `database.py`: SQLAlchemy session management, connection pooling

---

## State Machines

### Audit Lifecycle (src/backend/domain/audit.py)

```
PLANNED → IN_PROGRESS → FINDINGS_RECORDED → REMEDIATION_IN_PROGRESS → CLOSED
```

**Immutability Rule**: Once CLOSED, audit and all findings are immutable.

**Tests**: `tests/unit/test_audit_lifecycle.py` (9 tests, AC-02, AC-03)

---

### Finding Lifecycle (src/backend/domain/finding.py)

```
OPEN → AWAITING_REVIEW → REMEDIATED | RE_OPEN
                            ↓
                       (cycle allowed)
```

**Duty Separation**: Owner submits, Reviewer (≠ Owner) approves.

**Tests**: `tests/unit/test_finding_service.py` (12 tests, AC-04, AC-05)

---

## SLA Arithmetic Rules

**Integer Days ONLY** (src/backend/services/sla_service.py):

```python
CRITICAL = 7 days
HIGH = 30 days
MEDIUM = 60 days
LOW = 90 days

due_date = created_date + severity_days  # Integer arithmetic
days_remaining = max(0, due_date - today)  # Never negative
escalated = days_remaining == 0  # Exactly at or past deadline
```

**Tests**: `tests/unit/test_sla_engine.py` (20 tests, AC-05)

**Edge Cases Validated**:
- Leap years (Feb 28 → Mar 10 on non-leap, Feb 28 → Mar 6 on leap)
- Month boundaries (Jan 31 + 7 days)
- Year transitions (Dec 24 + 7 days = Jan 1)

---

## Separation of Duties Enforcement

**Rule**: Finding owner cannot approve own remediation.

**Implementation**: 
- Service layer validation (RemediationService.approve_as_remediated)
- SQL constraint: `reviewer_id ≠ owner_id`
- Architecture test: `tests/architecture/test_layering.py:SeparationOfDutiesTest`

**Tests**: `tests/unit/test_remediation_service.py::test_separate_duties_*` (5 tests, AC-06, AC-07)

---

## Append-Only Audit Trail

**Rule**: All findings, decisions, evidence immutable once logged.

**Implementation**:
- `AuditLogRepository` appends only (no updates)
- `FindingRepository` stores state transition history
- `RemediationRepository` tracks evidence uploads immutably

**Tests**: `tests/unit/test_nfrs.py::test_nfr_append_only_history` (3 tests, NFR-02)

---

## RBAC Enforcement

**4 Roles** (src/backend/domain/enums.py, UserManagementService):

| Role | Permissions (27 total) |
|------|------------------------|
| ADMIN | All (audit create, control publish, user manage) |
| AUDITOR | View all findings, record findings |
| OWNER | Create findings, submit for review, upload evidence |
| REVIEWER | View assigned findings, approve/reject remediation |

**Tests**: `tests/unit/test_user_management.py` (25 tests, AC-10)

---

## Key Contracts

| Service | Input | Output | Side Effects |
|---------|-------|--------|--------------|
| `AuditService.start_audit()` | audit_id | state=IN_PROGRESS | Audit transition PLANNED→IN_PROGRESS |
| `FindingService.record_finding()` | control_id, severity | Finding(state=OPEN) | Finding created, audit log entry |
| `FindingService.submit_for_review()` | finding_id, owner_id | state=AWAITING_REVIEW | SLA due date computed, audit log |
| `RemediationService.approve_as_remediated()` | remediation_id, reviewer_id | state=REMEDIATED | Duty check, audit log, dashboard update |
| `SLAService.compute_due_date()` | created, severity | datetime | Integer days, clamped ≥ created_date |
| `EscalationService.escalate_findings()` | audit_id | findings[] | Escalation state=OPEN→ACKNOWLEDGED, notifications |

---

## Testing Strategy

- **Unit Tests** (115 tests): Each service fully tested in isolation
- **Integration Tests** (via pytest fixtures): MySQL in-process, SQLAlchemy transactions
- **Architecture Tests** (3 test classes): Layering rules, immutability, duties
- **Coverage**: 85%+ code coverage, coverage.xml artifact

---

## Development Workflow

1. **Red**: Write failing test (service call, expected behavior)
2. **Green**: Implement service + repository to pass test
3. **Refactor**: Extract helpers, simplify logic, add logging
4. **Commit**: One commit per test file (8-15 tests each)
5. **PR**: Branch → test suite pass → Claude Code review → merge

---

## Running Locally

```bash
# Install
poetry install

# Run backend (reload on file changes)
poetry run uvicorn src.backend.main:app --reload

# Run all tests
poetry run pytest tests/ -v

# Run with coverage
poetry run pytest tests/ --cov=src.backend --cov-report=xml

# Access API docs
http://localhost:8000/docs
```

---

**Next**: `src/frontend/CLAUDE.md` for React component architecture.
