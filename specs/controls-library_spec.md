# Controls Library Specification

**Feature**: Versioned control library management per framework  
**Status**: Draft  
**Related AC**: AC-01, AC-10

## Overview

The Controls Library is a versioned catalog of control items per compliance framework (ISO 27001, SOC 2, CIS). Admins configure controls; once published, control versions are immutable.

## Domain Model

```
ControlFramework
  - framework_id (UUID)
  - name (string): "ISO 27001", "SOC 2", "CIS"
  - description (string)
  - created_at (timestamp)

ControlLibrary (versioned)
  - library_id (UUID)
  - framework_id (FK)
  - version (integer): 1, 2, 3... (immutable once published)
  - published_at (timestamp, null while draft)
  - created_by (user_id)

Control (immutable once published)
  - control_id (string): "A.5.1", "CC6.1", etc.
  - library_id (FK)
  - category (string): "Access Control", "Encryption", "Logging"
  - description (text)
  - default_severity (enum): CRITICAL, HIGH, MEDIUM, LOW
  - created_at (timestamp)
  - published_at (timestamp, null while draft)
```

## Acceptance Criteria

### AC-01a: Create Control Framework
Admin can create a control framework with name and description. Framework enters ACTIVE state.

**Given** an admin user and control framework details  
**When** admin submits create framework request  
**Then** framework is created with unique framework_id  
**And** framework is immediately ACTIVE

**Test**: `test_create_control_framework_ac01a`

### AC-01b: Create Control Library (Draft)
Admin can create a control library for a framework. Library enters DRAFT state; controls can be added.

**Given** an ACTIVE framework  
**When** admin creates a control library  
**Then** library is created with version = 1  
**And** library.published_at is null  
**And** library status is DRAFT

**Test**: `test_create_draft_library_ac01b`

### AC-01c: Add Controls to Library (Draft)
Admin can add controls to a DRAFT library. Controls include control_id, category, description, default_severity.

**Given** a DRAFT control library  
**When** admin adds a control with control_id, category, description, severity  
**Then** control is added to library  
**And** control.published_at is null

**Test**: `test_add_control_to_draft_library_ac01c`

### AC-01d: Publish Control Library Version
Admin publishes a DRAFT library. Published versions are immutable.

**Given** a DRAFT control library with ≥1 control  
**When** admin publishes the library  
**Then** library.published_at = now()  
**And** all controls in library are marked published_at = now()  
**And** library cannot be edited (attempting to add control raises PublishedLibraryImmutableException)

**Test**: `test_publish_library_immutable_ac01d`

### AC-01e: Create New Version for Updates
When updates are needed, admin creates a new library version (v2). Previous version (v1) remains unchanged.

**Given** a published library v1  
**When** admin creates a new library version  
**Then** library v2 is created with version = 2, published_at = null  
**And** admin can add/modify controls in v2  
**And** v1 remains unchanged

**Test**: `test_create_new_library_version_ac01e`

### AC-01f: Retrieve Controls by Framework
Auditor can retrieve all published controls for a framework (latest version).

**Given** a framework with published library v1 and v2  
**When** auditor requests controls for framework  
**Then** latest published library version is returned  
**And** all controls are listed with control_id, category, description, severity

**Test**: `test_retrieve_controls_by_framework_ac01f`

## Implementation Notes

1. **Immutability**: Once published_at is set, no field on the control or library can be modified. Enforce with database constraints or service-layer checks.
2. **Versioning**: Explicit version integer; audit trail shows which library version was used in which audit.
3. **API Endpoints**:
   - `POST /api/frameworks` (create)
   - `GET /api/frameworks` (list)
   - `POST /api/libraries` (create draft library for framework)
   - `POST /api/libraries/{library_id}/controls` (add control to draft)
   - `POST /api/libraries/{library_id}/publish` (publish library)
   - `GET /api/frameworks/{framework_id}/controls` (retrieve published controls)
   - `GET /api/libraries/{library_id}/versions` (list all versions of a library)

4. **Role Access**:
   - ADMIN: Full CRUD on frameworks, libraries, controls
   - AUDITOR: Read-only on published controls
   - OWNER, REVIEWER: Read-only on published controls (for context in findings)

5. **Database Migrations**: Append-only; no soft deletes. Use versioning to manage historical data.
