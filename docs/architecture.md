# SecureGate: Architecture & Design

**Version**: 1.0

## 1. Layered Architecture Diagram

```
┌─────────────────────────────────────────────────────┐
│          FastAPI Controllers (REST API)              │
│  /audits  /findings  /remediations  /users  /health │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│          Service Layer (Business Logic)              │
│  AuditService  FindingService  RemediationService   │
│  SlaService  EscalationService  DashboardService    │
│  UserManagementService  ControlsLibraryService     │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│       Repository Layer (Data Access)                │
│  AuditRepository  FindingRepository                 │
│  RemediationRepository  EscalationRepository        │
│  SlaRepository  ControlLibraryRepository            │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│          Domain Layer (Business Rules)              │
│  Entities  Enums  Exceptions  Value Objects         │
│  State Machines  SLA Rules  RBAC Permissions        │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│       Infrastructure Layer (Cross-Cutting)          │
│  Logging  Auth Middleware  Health Checks            │
│  Error Handling  Correlation IDs  Masking           │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│            MySQL Database (Persistent)              │
│  Tables: audits, findings, remediations, evidence   │
│  Append-only audit logs, versioned libraries        │
└─────────────────────────────────────────────────────┘
```

## 2. Data Flow: Audit-to-Remediation Lifecycle

```
1. ADMIN creates control library
   ↓ (ControlsLibraryService.create)
   
2. AUDITOR plans audit
   ↓ (AuditService.create_audit)
   Audit state: PLANNED
   
3. AUDITOR records finding against control
   ↓ (FindingService.record_finding)
   Finding state: OPEN
   SLA due_date computed (SlaService.compute_due_date)
   Owner assigned
   
4. OWNER views finding, prepares remediation
   ↓ (RemediationService.create_remediation)
   Remediation state: OPEN
   
5. OWNER uploads evidence, submits for review
   ↓ (RemediationService.mark_evidence_uploaded)
   Finding state transitions: OPEN → AWAITING_REVIEW
   
6. REVIEWER approves or rejects
   ✓ Approve: Finding → REMEDIATED, Audit progresses
   ✗ Reject: Finding → RE_OPEN, loop to step 4
   
7. All findings remediated
   ↓ (AuditService.close_audit)
   Audit state: CLOSED (immutable)
```

## 3. Key Architectural Patterns

### 3.1 State Machine Validation
Every entity with state follows a strict state diagram enforced at the Repository layer:
- Audit: PLANNED → IN_PROGRESS → FINDINGS_RECORDED → REMEDIATION_IN_PROGRESS → CLOSED
- Finding: OPEN ⇄ RE_OPEN → AWAITING_REVIEW → REMEDIATED
- Remediation: OPEN → IN_PROGRESS → EVIDENCE_UPLOADED → APPROVED

**Enforcement**: Repository.transition_state() validates before updating

### 3.2 Separation of Duties
- **Finding owner** ≠ **Remediation reviewer** (enforced at RemediationService.approve_remediation)
- **Violation**: SeparationOfDutiesViolationException raised
- **Audit trail**: Every approval records actor

### 3.3 Append-Only Audit Logs
Every state transition creates immutable history entry:
```python
{
  "from_state": "OPEN",
  "to_state": "AWAITING_REVIEW",
  "transitioned_by": "auditor@example.com",
  "at": "2026-12-19T13:11:00Z"
}
```
No edits, only appends. Database constraint: no updates to history rows.

### 3.4 Integer-Day SLA Arithmetic
No floating-point calculations:
```python
due_date = created_at + timedelta(days=sla_days)  # Always integer days
days_remaining = (due_date - now).days  # Integer, clamped to 0
is_overdue = now > due_date  # Boolean check, not fractional
```

### 3.5 RBAC with Scoped Access
- **ADMIN**: All findings, all audits, all users
- **AUDITOR**: Create audits, record findings, view all
- **OWNER**: View only assigned findings, submit remediations
- **REVIEWER**: Approve remediations, escalate findings

**Enforcement**: AuthMiddleware at controller layer, RoleBasedAccessControl in services

### 3.6 Immutability Rules
1. **Published control libraries**: Version bumped, cannot edit old version
2. **Closed audits**: Transition blocked, no new findings allowed
3. **Remediation decisions**: Logged with timestamp, actor, immutable
4. **SLA computations**: Recorded at finding creation, not recalculated

## 4. Technology Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| API | FastAPI | Async, automatic OpenAPI docs, type safety |
| ORM | SQLAlchemy | Flexible queries, audit trail support |
| Database | MySQL | ACID transactions, proven for compliance |
| Testing | pytest | Comprehensive, TDD-friendly |
| UI Testing | Playwright | Cross-browser, headed & headless modes |
| Logging | JSON structured | Machine-readable, searchable |

## 5. Database Schema (Conceptual)

```sql
-- Core entities
audits (id, state, framework_id, target_end_date, created_at, closed_at)
findings (id, audit_id, control_id, severity, state, owner, due_date, created_at)
remediations (id, finding_id, owner, state, evidence_count, created_at, approved_at)
evidence_uploads (id, remediation_id, file_name, file_path, uploaded_by, uploaded_at)
escalations (id, finding_id, priority, state, created_at, resolved_at)

-- Reference data
control_libraries (id, framework, version, state, published_at)
controls (id, library_id, control_id, description, severity)
users (id, email, role, is_active, created_at)

-- Audit trails
audit_state_history (audit_id, from_state, to_state, transitioned_by, at)
finding_state_history (finding_id, from_state, to_state, transitioned_by, at)
remediation_approval_history (remediation_id, from_state, to_state, transitioned_by, at)
```

## 6. Deployment Architecture

```
┌─────────────────┐
│   React SPA     │  (Frontend, deployed to CDN)
│  (Port 3000)    │
└────────┬────────┘
         │ HTTPS
┌────────▼────────┐
│  FastAPI App    │  (Backend, deployed to container)
│  (Port 8000)    │
└────────┬────────┘
         │ JDBC
┌────────▼────────┐
│  MySQL Server   │  (Persistent data)
│  (Port 3306)    │
└─────────────────┘
```

**Scaling Strategy**:
- API: Horizontal (multiple container instances, load balancer)
- Database: Vertical (upgraded MySQL instance, read replicas for dashboards)
- Storage: S3-compatible (for evidence files, out of scope MVP)

---

**Last Updated**: 2026-12-19  
**Next Review**: After Phase 3 (Frontend implementation)
