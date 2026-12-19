# Control Library Feature Specification

## Overview
Control library for audit frameworks (ISO 27001, SOX, SOC 2, etc.).

## Acceptance Criteria

### AC-01: Create Control Library

Publish versioned control library with 500+ controls organized by domain.

**Given** auditor with ADMIN role
**When** publishing new control library
**Then** library becomes immutable, version incremented, audit log created

### AC-01a: Library Versioning
- Version format: MAJOR.MINOR.PATCH
- Each publish increments version
- Previous versions remain accessible (read-only)

### AC-01b: Control Organization
- Controls grouped by domain (Access, Data, Operations, etc.)
- Search by name, ID, or domain
- Export to CSV/JSON

### AC-01c: Immutability
- Published library cannot be edited
- Published library cannot be deleted
- Versioning allows framework updates without breaking audits

## Implementation
- ControlLibraryModel: Immutable value object
- ControlLibraryService: Versioning + publish logic
- ControlLibraryRepository: Version storage
- Architecture test: Published libraries must be immutable
