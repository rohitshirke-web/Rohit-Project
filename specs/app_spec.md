# SecureGate: Compliance Audit & Remediation Platform

**Version**: 1.0  
**Status**: Draft  
**Owner**: AI-Native Engineering Team  

## 1. Overview

SecureGate is an enterprise compliance audit and remediation platform enabling organizations to plan audits against control frameworks (ISO 27001, SOC 2, CIS), record findings with severity levels, assign remediation owners, track evidence, and close findings within SLA constraints.

## 2. Problem Statement

Enterprises manage compliance across multiple frameworks but lack integrated visibility into:
- Control coverage across frameworks
- Finding remediation status and SLA compliance
- Separation of duties in finding approval workflows
- Evidence audit trails for findings and remediations

## 3. Solution Vision

A unified GRC platform where:
- Admins configure control libraries and SLA rules
- Auditors plan audits and record findings against controls
- Owners submit remediation evidence
- Reviewers approve remediations under separation-of-duties rules
- Dashboards provide real-time compliance visibility

## 4. Key Actors & Journeys

### Auditor Workbench
- Create audit plans against frameworks with target end dates
- Record findings against control items with severity
- Monitor audit progress and completion

### Owner Workbench
- View assigned findings with computed due dates
- Upload remediation evidence
- Submit for review

### Reviewer Workbench
- Review submitted remediations
- Approve (REMEDIATED) or reject (RE_OPEN) with comments
- Cannot approve own findings (separation of duties)

### Admin Console
- Configure control libraries per framework
- Define SLA rules per severity
- Manage users and role assignments
- Review escalation queue for overdue items

## 5. Acceptance Criteria

### AC-01: Controls Library Configuration
Admin can configure control libraries against frameworks (ISO 27001, SOC 2, CIS) with control_id, description, category, and default severity. Published control versions are immutable.

### AC-02: Audit Plan Creation
Auditor can create an audit plan with framework selection, scope, and target end date. Audit enters PLANNED state with unique audit_id.

### AC-03: Audit Lifecycle Enforcement
Audit states progress: PLANNED → IN_PROGRESS → FINDINGS_RECORDED → REMEDIATION_IN_PROGRESS → CLOSED. Invalid transitions raise InvalidAuditStateException.

### AC-04: Finding Recording
Auditor records findings against control items with severity (CRITICAL/HIGH/MEDIUM/LOW), description, and evidence references. Each finding enters OPEN state with assigned owner and computed due date.

### AC-05: SLA-Based Due Date Computation
Due date computed from severity-based SLA rules:
- CRITICAL: 7 days
- HIGH: 30 days
- MEDIUM: 60 days
- LOW: 90 days

SLA rules are versioned and mutable.

### AC-06: Evidence Upload
Owner uploads remediation evidence (file metadata captured; storage stubbed) and moves finding to AWAITING_REVIEW state.

### AC-07: Remediation Review
Reviewer marks finding as REMEDIATED or RE_OPENS with comment. Transitions are append-only and audited. Reviewer cannot approve own findings.

### AC-08: Overdue Escalation
Findings where now > due_date are flagged ESCALATED and surfaced in admin escalation queue.

### AC-09: Compliance Dashboard
Displays:
- Control coverage percentage
- Open findings by severity
- Overdue items by owner
- Audit progress
- Per-framework summary

### AC-10: User & Role Management
Admin creates users (AUDITOR/OWNER/REVIEWER/ADMIN) with role assignment. Scoped access enforced: owners see only assigned findings.

## 6. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-01 | SLA-day arithmetic uses integer days and date math—never floating-point |
| NFR-02 | Audit records, findings, evidence references, and remediation decisions are append-only |
| NFR-03 | Sensitive system details (IPs, hostnames, credentials, asset IDs) masked in logs |
| NFR-04 | Authentication at controller layer; role-based access; owners see only own findings |
| NFR-05 | Database migrations are append-only |
| NFR-06 | Structured JSON logs with request correlation IDs and finding_id/audit_id |
| NFR-07 | Health endpoint returns 200 within 1 second of successful startup |
| NFR-08 | Architecture enforced by tests—finding owner cannot approve own remediation; closed audits immutable; published controls immutable |

## 7. Technology Stack

- **Backend**: Python + FastAPI
- **Frontend**: React
- **Database**: MySQL
- **Build/Dependency**: pip + Poetry
- **CI/CD**: GitLab CI or GitHub Actions with Claude Code Action
- **MCP**: Playwright MCP for UI validation
- **Plugin**: Claude Harness Engine

## 8. Out of Scope

- Real vulnerability scanners or SIEM integration
- Real secrets management or cloud-account scanning
- Actual compliance certification
- Real evidence storage (S3/Blob)—metadata only
- Live GRC vendor integration (Archer, ServiceNow)
- Production deployment, secret management, multi-region
