# Controls Library Agent

**Role**: Implement versioned control library management 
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
- Unit tests for through 

## Success Criteria

- Create control framework ✓
- Create draft control library ✓
- Add controls to draft library ✓
- Publish library (immutable) ✓
- Create new library version ✓
- Retrieve published controls ✓
- All tests tagged with test identifiers
- Code coverage ≥90%
- No direct queries to framework/control tables outside service layer

## Dependencies

- Domain models: Framework, ControlLibrary, Control
- Exceptions: PublishedLibraryImmutableException, FrameworkNotFound
- Role: ADMIN for write, AUDITOR for read
