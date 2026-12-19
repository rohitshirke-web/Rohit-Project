# Dashboards & Reporting Specification

**Feature**: Compliance dashboards and real-time reporting  
**Status**: Draft  
**Related AC**: AC-09

## Overview

Dashboards provide real-time visibility into compliance status across audits, findings, and remediation progress. Dashboards are role-scoped (auditors see audit progress, admins see enterprise view).

## Dashboard Types

### 1. Compliance Overview (Admin Dashboard)

Displays enterprise-wide compliance status.

**Components**:
- **Framework Summary**: Per-framework metrics (ISO 27001, SOC 2, CIS)
  - Control coverage percentage: (closed_findings / total_controls) × 100
  - Open findings by severity (count: CRITICAL, HIGH, MEDIUM, LOW)
  - Audit status: PLANNED, IN_PROGRESS, FINDINGS_RECORDED, REMEDIATION_IN_PROGRESS, CLOSED
  
- **Findings by Severity**: Pie/donut chart
  - CRITICAL: X findings (Y% of total)
  - HIGH: X findings (Y% of total)
  - MEDIUM: X findings (Y% of total)
  - LOW: X findings (Y% of total)
  
- **Overdue Findings**: List of escalated (overdue) findings
  - Display: control_id, severity, due_date, days_overdue, owner_id
  - Sortable: by days_overdue (descending), severity
  
- **Remediation Status**: Findings by state
  - OPEN: X findings
  - AWAITING_REVIEW: X findings
  - REMEDIATED: X findings
  - Trend: 7-day remediation rate (% findings closed per day)

- **SLA Compliance**: Percentage of findings closed by due date
  - SLA_compliant = (closed_on_time / total_closed) × 100
  - Target: ≥95%

### 2. Audit Progress (Auditor Dashboard)

Displays audits assigned to auditor and their findings status.

**Components**:
- **Active Audits**: List of audits in PLANNED, IN_PROGRESS, or FINDINGS_RECORDED
  - Display: audit_id, framework, scope, target_end_date, state, progress_percentage
  - Progress = (findings_recorded / estimated_findings) × 100
  
- **Findings Recorded**: Findings per audit
  - Breakdown by severity (CRITICAL, HIGH, MEDIUM, LOW)
  - Count of findings in each state (OPEN, AWAITING_REVIEW, REMEDIATED)
  
- **Remediation Pipeline**: 
  - Findings awaiting review (by owner)
  - Findings recently remediated (last 7 days)

### 3. Owner Workbench (Remediation Owner Dashboard)

Displays findings assigned to owner and remediation status.

**Components**:
- **Assigned Findings**: List of findings assigned to owner
  - Display: finding_id, control_id, audit, severity, due_date, days_remaining, state
  - Sortable: by days_remaining (ascending), severity
  - Filterable: by state (OPEN, AWAITING_REVIEW)
  
- **SLA Status**: 
  - Findings at risk (days_remaining ≤ 7)
  - Findings overdue (days_remaining = 0)
  
- **Recent Activity**:
  - Findings recently approved (last 7 days)
  - Findings recently rejected (requires resubmission)

### 4. Reviewer Workbench (Reviewer Dashboard)

Displays findings awaiting review and reviewer metrics.

**Components**:
- **Awaiting Review**: List of findings in AWAITING_REVIEW state
  - Display: finding_id, control_id, audit, severity, due_date, owner, days_remaining, evidence_count
  - Sortable: by severity (CRITICAL first), days_remaining
  
- **Reviewer Queue**: 
  - Total findings reviewed (all time)
  - Average review time (time between AWAITING_REVIEW → REMEDIATED/RE_OPEN)
  - Approval rate: (approved / (approved + rejected)) × 100

## Acceptance Criteria

### AC-09a: Compliance Overview Dashboard
Admin dashboard displays framework summary, open findings by severity, overdue items, and SLA compliance.

**Given** admin user  
**When** admin accesses compliance overview dashboard  
**Then** dashboard displays:
  - Control coverage percentage per framework
  - Open findings count by severity
  - Overdue findings list (sortable by days_overdue)
  - SLA compliance rate (% findings closed on time)
  - Audit state distribution (PLANNED, IN_PROGRESS, etc.)

**Test**: `test_compliance_overview_dashboard_ac09a`

### AC-09b: Real-Time Findings Summary
Findings metrics update in real-time as findings progress through states.

**Given** a finding transitioning from OPEN → AWAITING_REVIEW → REMEDIATED  
**When** viewing compliance dashboard  
**Then** open_findings count decreases as finding closes  
**And** remediated_findings count increases  
**And** SLA_compliance_rate recalculated

**Test**: `test_findings_summary_real_time_ac09b`

### AC-09c: Overdue Findings Escalation Queue
Admin can view escalated (overdue) findings with owner, control, and days overdue.

**Given** findings with due_date in the past  
**When** admin opens escalation queue  
**Then** findings listed in descending order of days_overdue  
**And** each shows: control_id, severity, due_date, owner, days_overdue

**Test**: `test_overdue_escalation_queue_ac09c`

### AC-09d: Per-Framework Compliance Summary
Dashboard breaks down findings and audit status by framework.

**Given** active audits across ISO 27001, SOC 2, CIS  
**When** admin views framework summary  
**Then** each framework shows:
  - Total controls audited
  - Control coverage %
  - Open findings by severity
  - Audit state distribution

**Test**: `test_framework_compliance_summary_ac09d`

### AC-09e: Auditor Progress Tracking
Auditor dashboard shows active audits and findings recorded.

**Given** auditor with active audits  
**When** auditor accesses dashboard  
**Then** dashboard displays:
  - List of active audits (PLANNED, IN_PROGRESS, FINDINGS_RECORDED)
  - Findings recorded per audit
  - Progress % (findings_recorded / estimated)
  - Findings by severity and state

**Test**: `test_auditor_progress_tracking_ac09e`

### AC-09f: Owner Workbench - Assigned Findings
Owner dashboard shows findings assigned to them with SLA context.

**Given** owner with assigned findings  
**When** owner accesses workbench  
**Then** dashboard displays:
  - Assigned findings list (sortable by days_remaining, severity)
  - SLA status (findings at risk, overdue)
  - Recent activity (approved/rejected findings)

**Test**: `test_owner_workbench_assigned_findings_ac09f`

### AC-09g: Reviewer Workbench - Awaiting Review
Reviewer dashboard shows findings awaiting review.

**Given** reviewer with findings awaiting review  
**When** reviewer accesses workbench  
**Then** dashboard displays:
  - Findings in AWAITING_REVIEW (sorted by severity)
  - Evidence count per finding
  - Days remaining for each finding
  - Reviewer metrics (approval rate, avg review time)

**Test**: `test_reviewer_workbench_awaiting_review_ac09g`

### AC-09h: Dashboard Filtering and Export
Dashboards support filtering by severity, audit, framework, and owner. Data exportable to CSV.

**Given** compliance dashboard  
**When** admin applies filters (severity=CRITICAL, framework=ISO27001)  
**Then** dashboard shows filtered findings  
**And** admin can export filtered results to CSV

**Test**: `test_dashboard_filtering_and_export_ac09h`

## Implementation Notes

1. **Real-Time Updates**: 
   - Use computed properties or materialized views for metrics
   - Or use message queue (e.g., Celery) to update dashboard cache on finding state changes
   - Consider WebSocket for real-time dashboard refresh (stretch goal)

2. **Role-Scoped Dashboards**:
   - ADMIN: Compliance Overview, Framework Summary, Escalation Queue
   - AUDITOR: Audit Progress, Findings Recorded
   - OWNER: Assigned Findings, SLA Status
   - REVIEWER: Awaiting Review, Reviewer Metrics
   - Enforce role-based access in API and frontend

3. **API Endpoints**:
   - `GET /api/dashboards/compliance-overview` (admin)
   - `GET /api/dashboards/audit-progress` (auditor)
   - `GET /api/dashboards/owner-workbench` (owner)
   - `GET /api/dashboards/reviewer-workbench` (reviewer)
   - `GET /api/dashboards/framework-summary?framework_id=X` (admin)
   - `GET /api/dashboards/escalation-queue` (admin)
   - `GET /api/dashboards/export?format=csv&filters=...` (export)

4. **Frontend Components** (React):
   - `ComplianceOverviewDashboard.tsx` → displays framework summary, findings, SLA metrics
   - `AuditProgressDashboard.tsx` → displays audits and progress
   - `OwnerWorkbench.tsx` → displays assigned findings with SLA context
   - `ReviewerWorkbench.tsx` → displays findings awaiting review
   - `ChartComponents/` → Pie charts, bar charts, tables for metrics

5. **Database Queries**:
   - Optimize finding aggregations (group by severity, state, audit)
   - Index on (finding.state, finding.due_date, finding.owner_id) for fast queries
   - Consider materialized view for metrics if queries are slow

6. **Stretch Goals**:
   - Real-time WebSocket updates for dashboard metrics
   - Multi-select filtering (e.g., severity IN [CRITICAL, HIGH])
   - Custom dashboard builder for admins
   - Scheduled report delivery (email PDF)

## Example Dashboard Wireframe

```
┌─ Compliance Overview Dashboard ─────────────────────────┐
│                                                           │
│  Framework Summary        │  Findings by Severity        │
│  ├─ ISO 27001: 85% cov  │  ├─ CRITICAL: 5 (5%)         │
│  ├─ SOC 2: 72% cov      │  ├─ HIGH: 15 (15%)            │
│  └─ CIS: 65% cov        │  ├─ MEDIUM: 35 (35%)          │
│                          │  └─ LOW: 45 (45%)             │
│                          │                               │
│  Overdue Findings        │  SLA Compliance: 94% 📊      │
│  ├─ CTL-5: 3 days over  │  Trend: ↑ +2% from last week  │
│  ├─ CTL-12: 7 days over │                               │
│  └─ CTL-23: 1 day over  │  Open: 100  Remediated: 500   │
│                          │  Awaiting Review: 25           │
└─────────────────────────────────────────────────────────┘
```
