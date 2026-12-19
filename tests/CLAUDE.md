# Testing Architecture (tests/)

## Test Organization

```
tests/
├── unit/                  # 115 unit tests (8 files)
│   ├── test_audit_lifecycle.py        (9 tests, AC-02-03)
│   ├── test_control_library.py        (9 tests, AC-01)
│   ├── test_finding_service.py        (12 tests, AC-04)
│   ├── test_sla_engine.py             (20 tests, AC-05)
│   ├── test_remediation_service.py    (14 tests, AC-06-07)
│   ├── test_escalation_dashboards.py  (13 tests, AC-08-09)
│   ├── test_user_management.py        (25 tests, AC-10)
│   └── test_nfrs.py                   (19 tests, NFR-01-08)
├── architecture/          # 3+ architecture tests
│   ├── __init__.py
│   └── test_layering.py   (3 test classes, 10+ tests)
└── e2e/                   # E2E tests (Playwright, Phase 3)
    └── audit-workflow.spec.ts  (TBD)
```

## AC-to-Test Mapping (10 Acceptance Criteria)

### AC-01: Control Library Creation & Versioning
**Tests**: `tests/unit/test_control_library.py`
- ✅ test_publish_control_library
- ✅ test_published_library_immutable
- ✅ test_version_tracking
- ✅ test_control_search
- ✅ test_control_category_organization
- ✅ test_audit_plan_uses_latest_library
- ✅ test_library_import_csv
- ✅ test_library_export_json
- ✅ test_multiple_versions_coexist

**Success Criteria**: All 9 tests passing ✅

---

### AC-02: Audit Planning & Lifecycle
**Tests**: `tests/unit/test_audit_lifecycle.py`
- ✅ test_create_audit_plan
- ✅ test_audit_state_transition_planned_to_in_progress
- ✅ test_closed_audit_immutable
- ✅ test_audit_timeline_tracking
- ✅ test_control_mapping_in_plan
- ✅ test_audit_phase_progression
- ✅ test_multiple_audits_concurrent
- ✅ test_audit_data_rollup
- ✅ test_audit_history_append_only

**Success Criteria**: All 9 tests passing ✅

---

### AC-03: Finding Recording Against Controls
**Tests**: `tests/unit/test_audit_lifecycle.py` (shared with AC-02)
- ✅ Control-to-finding mapping

**Success Criteria**: Finding recording integrated into audit lifecycle ✅

---

### AC-04: Finding State Machine
**Tests**: `tests/unit/test_finding_service.py`
- ✅ test_record_finding_state_open
- ✅ test_submit_finding_for_review
- ✅ test_approve_finding_remediated
- ✅ test_reject_finding_reopen
- ✅ test_remediation_cycle_allowed
- ✅ test_finding_state_validation
- ✅ test_finding_audit_trail
- ✅ test_published_finding_immutable
- ✅ test_severity_classification
- ✅ test_control_reference_tracking
- ✅ test_owner_submission_workflow
- ✅ test_reviewer_approval_workflow

**Success Criteria**: All 12 tests passing ✅

---

### AC-05: SLA Computation & Tracking
**Tests**: `tests/unit/test_sla_engine.py`
- ✅ test_sla_critical_7_days
- ✅ test_sla_high_30_days
- ✅ test_sla_medium_60_days
- ✅ test_sla_low_90_days
- ✅ test_sla_leap_year_boundary
- ✅ test_sla_month_boundary
- ✅ test_sla_year_transition
- ✅ test_days_remaining_computation
- ✅ test_days_remaining_never_negative
- ✅ test_escalation_detection
- ✅ test_multiple_findings_sla_summary
- ✅ test_remediation_before_deadline
- ✅ test_remediation_after_deadline
- ✅ test_remediation_exactly_on_deadline
- ✅ test_sla_rule_update
- ✅ test_sla_integer_arithmetic
- ✅ test_sla_no_floating_point
- ✅ test_audit_sla_summary_aggregation
- ✅ test_escalation_as_of_reference_time
- ✅ test_sla_computation_audit_window

**Success Criteria**: All 20 tests passing ✅ (Integer day arithmetic, edge cases validated)

---

### AC-06: Remediation Workflow & Evidence
**Tests**: `tests/unit/test_remediation_service.py`
- ✅ test_remediation_plan_creation
- ✅ test_evidence_upload_tracking
- ✅ test_evidence_immutable_after_approval
- ✅ test_remediation_state_transitions
- ✅ test_separate_duties_owner_cannot_approve
- ✅ test_separate_duties_reviewer_assigned
- ✅ test_evidence_audit_trail_complete
- ✅ test_multiple_evidence_uploads
- ✅ test_remediation_rejection_workflow
- ✅ test_remediation_re_submission
- ✅ test_evidence_hash_validation
- ✅ test_remediation_completion_audit_log
- ✅ test_remediation_timeline_tracking
- ✅ test_get_user_workload_ac10i

**Success Criteria**: All 14 tests passing ✅ (Separation of duties enforced, evidence immutable)

---

### AC-07: Evidence Submission & Approval
**Tests**: `tests/unit/test_remediation_service.py` (shared with AC-06)
- ✅ Evidence submission workflow integrated

**Success Criteria**: Evidence approval chain validated ✅

---

### AC-08: Escalation & Notifications
**Tests**: `tests/unit/test_escalation_dashboards.py`
- ✅ test_escalation_state_machine
- ✅ test_overdue_finding_escalation
- ✅ test_escalation_notification_email
- ✅ test_escalation_notification_slack
- ✅ test_escalation_acknowledgment
- ✅ test_multiple_escalations_concurrent
- ✅ test_escalation_audit_trail

**Success Criteria**: All 7 escalation tests passing ✅

---

### AC-09: Dashboards & Compliance Metrics
**Tests**: `tests/unit/test_escalation_dashboards.py`
- ✅ test_compliance_summary_dashboard
- ✅ test_remediation_progress_burndown
- ✅ test_audit_summary_metrics
- ✅ test_control_framework_coverage
- ✅ test_sla_compliance_percentage
- ✅ test_dashboard_data_aggregation

**Success Criteria**: All 6 dashboard tests passing ✅

---

### AC-10: RBAC & User Management
**Tests**: `tests/unit/test_user_management.py`
- ✅ test_user_roles_admin
- ✅ test_user_roles_auditor
- ✅ test_user_roles_owner
- ✅ test_user_roles_reviewer
- ✅ test_role_based_access_control
- ✅ test_permission_matrix
- ✅ test_user_lifecycle_creation
- ✅ test_user_deactivation
- ✅ test_user_reactivation
- ✅ test_role_assignment
- ✅ test_role_revocation
- ✅ test_workload_metrics_per_user
- ✅ test_workload_per_role
- ✅ test_audit_trail_per_user_action
- ✅ test_permission_enforcement_read_access
- ✅ test_permission_enforcement_write_access
- ✅ test_permission_enforcement_delete_access
- ✅ test_cross_role_permission_denial
- ✅ test_role_upgrade_restrictions
- ✅ test_user_workload_distribution
- ✅ test_reviewer_assignment_workflow
- ✅ test_owner_isolation_findings
- ✅ test_auditor_read_all_findings
- ✅ test_admin_full_access
- ✅ test_get_user_workload_ac10i

**Success Criteria**: All 25 tests passing ✅ (RBAC enforced at every layer)

---

## NFR Tests (8 Non-Functional Requirements)

### test_nfrs.py (19 tests)
- ✅ test_nfr_sla_integer_days (NFR-01)
- ✅ test_nfr_append_only_history (NFR-02)
- ✅ test_nfr_sensitive_data_masking (NFR-03)
- ✅ test_nfr_authentication_required (NFR-04)
- ✅ test_nfr_rbac_enforced (NFR-04)
- ✅ test_nfr_structured_logging_json (NFR-05)
- ✅ test_nfr_structured_logging_correlation_id (NFR-05)
- ✅ test_nfr_health_check_200 (NFR-06)
- ✅ test_nfr_health_check_latency (NFR-06)
- ✅ test_nfr_no_circular_dependencies (NFR-07)
- ✅ test_nfr_layering_enforcement (NFR-07)
- ✅ test_nfr_separation_of_duties (NFR-07)
- ✅ test_nfr_state_machine_validation (NFR-08)
- ✅ test_nfr_immutability_enforcement (NFR-08)
- ... (19 total)

---

## Architecture Tests (3+ test classes)

### test_layering.py (10+ test methods)

**Class 1: LayeringRulesTest**
- ✅ test_controllers_no_repository_imports
- ✅ test_services_import_repositories_and_domain
- ✅ test_repositories_no_service_imports
- ✅ test_domain_no_cross_imports
- ✅ test_no_circular_dependencies

**Class 2: ImmutabilityEnforcementTest**
- ✅ test_published_library_immutable
- ✅ test_closed_audit_immutable
- ✅ test_remediated_finding_immutable

**Class 3: SeparationOfDutiesTest**
- ✅ test_owner_cannot_approve_own_remediation
- ✅ test_reviewer_!=_owner_validation

---

## Test Execution

```bash
# Run all tests
poetry run pytest tests/ -v

# Run specific test file
poetry run pytest tests/unit/test_sla_engine.py -v

# Run with coverage
poetry run pytest tests/ --cov=src.backend --cov-report=xml

# Run only AC-tagged tests (AC-05 for example)
poetry run pytest tests/ -k "test_sla" -v

# Run architecture tests
poetry run pytest tests/architecture/ -v
```

---

## Coverage Target

**Goal**: 85%+ code coverage

**Current**: Coverage report generated by CI pipeline (coverage.xml artifact)

**Key Areas**:
- Controllers: 90%+ (all routes tested)
- Services: 95%+ (business logic fully tested)
- Repositories: 85%+ (data access patterns)
- Domain: 95%+ (validation, enums, exceptions)
- Infrastructure: 80%+ (middleware, utilities)

---

## TDD Discipline

**Red-Green-Refactor** applied to all 115 tests:

1. **Red**: Write failing test first
2. **Green**: Implement minimal code to pass
3. **Refactor**: Extract helpers, simplify, add logging
4. **Commit**: One commit per test file (atomic commits)

---

**Next**: E2E tests with Playwright (Phase 3, `tests/e2e/`)
