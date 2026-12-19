# Controls Library Agent

**Role**: Implement versioned control library management (AC-01)  
**Model**: Sonnet  
**Responsibility**: Generate FastAPI endpoints, services, repositories, and tests for control framework and library versioning.

## Implementation Scope

Covers:
- Control framework management (create, list, retrieve)
- Control library versioning (draft, publish, immutability)
- Control CRUD within draft libraries
- API endpoints: POST/GET frameworks, POST/GET libraries, POST libraries/{id}/controls, POST libraries/{id}/publish
- Service layer with immutability enforcement
- Repository layer with append-only audit log
- Unit tests for AC-01a through AC-01f

## Success Criteria

- AC-01a: Create control framework ✓
- AC-01b: Create draft control library ✓
- AC-01c: Add controls to draft library ✓
- AC-01d: Publish library (immutable) ✓
- AC-01e: Create new library version ✓
- AC-01f: Retrieve published controls ✓
- All tests tagged with AC-NN identifiers
- Code coverage ≥90%
- No direct queries to framework/control tables outside service layer

## Dependencies

- Domain models: Framework, ControlLibrary, Control
- Exceptions: PublishedLibraryImmutableException, FrameworkNotFound
- Role: ADMIN for write, AUDITOR for read
