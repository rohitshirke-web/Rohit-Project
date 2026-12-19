"""Controls library service layer"""
from typing import List, Optional
from uuid import UUID
from sqlalchemy.orm import Session

from ..domain.exceptions import PublishedLibraryImmutableException
from ..repositories.controls_library_repository import (
    ControlFrameworkRepository,
    ControlLibraryRepository,
    ControlRepository,
)


class ControlLibraryService:
    """Service for managing control frameworks and libraries"""

    def __init__(self, session: Session):
        self.session = session
        self.framework_repo = ControlFrameworkRepository(session)
        self.library_repo = ControlLibraryRepository(session)
        self.control_repo = ControlRepository(session)

    def create_framework(self, name: str, description: str) -> dict:
        """Create a new control framework (AC-01a)"""
        framework = self.framework_repo.create(name, description)
        return {
            "framework_id": str(framework.framework_id),
            "name": framework.name,
            "description": framework.description,
            "status": "ACTIVE",
            "created_at": framework.created_at.isoformat(),
        }

    def get_framework(self, framework_id: UUID) -> dict:
        """Get framework details"""
        framework = self.framework_repo.get_by_id(framework_id)
        return {
            "framework_id": str(framework.framework_id),
            "name": framework.name,
            "description": framework.description,
            "status": "ACTIVE",
            "created_at": framework.created_at.isoformat(),
        }

    def list_frameworks(self) -> List[dict]:
        """List all frameworks"""
        frameworks = self.framework_repo.list_all()
        return [
            {
                "framework_id": str(f.framework_id),
                "name": f.name,
                "description": f.description,
                "status": "ACTIVE",
            }
            for f in frameworks
        ]

    def create_library(self, framework_id: UUID, created_by: UUID) -> dict:
        """Create a new draft control library (AC-01b)"""
        library = self.library_repo.create(framework_id, created_by)
        return {
            "library_id": str(library.library_id),
            "framework_id": str(library.framework_id),
            "version": library.version,
            "status": "DRAFT",
            "created_at": library.created_at.isoformat(),
            "published_at": None,
        }

    def get_library(self, library_id: UUID) -> dict:
        """Get library details"""
        library = self.library_repo.get_by_id(library_id)
        return {
            "library_id": str(library.library_id),
            "framework_id": str(library.framework_id),
            "version": library.version,
            "status": library.status.value,
            "created_at": library.created_at.isoformat(),
            "published_at": library.published_at.isoformat() if library.published_at else None,
        }

    def add_control_to_library(self, library_id: UUID, control_id: str,
                               category: str, description: str,
                               default_severity: str) -> dict:
        """Add control to draft library (AC-01c)"""
        library = self.library_repo.get_by_id(library_id)
        library.assert_not_published()

        control = self.control_repo.create(
            control_id=control_id,
            library_id=library_id,
            category=category,
            description=description,
            default_severity=default_severity,
        )
        return {
            "control_id": control.control_id,
            "library_id": str(control.library_id),
            "category": control.category.value,
            "description": control.description,
            "default_severity": control.default_severity.value,
            "created_at": control.created_at.isoformat(),
            "published_at": None,
        }

    def publish_library(self, library_id: UUID) -> dict:
        """Publish control library - makes it immutable (AC-01d)"""
        library = self.library_repo.get_by_id(library_id)
        library.assert_not_published()

        self.control_repo.publish_all_in_library(library_id)
        published_library = self.library_repo.publish(library_id)

        return {
            "library_id": str(published_library.library_id),
            "framework_id": str(published_library.framework_id),
            "version": published_library.version,
            "status": "PUBLISHED",
            "created_at": published_library.created_at.isoformat(),
            "published_at": published_library.published_at.isoformat(),
        }

    def get_published_controls_by_framework(self, framework_id: UUID) -> dict:
        """Retrieve all published controls for framework (AC-01f)"""
        library = self.library_repo.get_latest_published_by_framework(framework_id)
        if not library:
            return {"framework_id": str(framework_id), "controls": [], "library_version": None}

        controls = self.control_repo.list_by_library(library.library_id)
        return {
            "framework_id": str(framework_id),
            "library_version": library.version,
            "published_at": library.published_at.isoformat(),
            "controls": [
                {
                    "control_id": c.control_id,
                    "category": c.category.value,
                    "description": c.description,
                    "default_severity": c.default_severity.value,
                }
                for c in controls
            ],
        }

    def list_library_versions(self, framework_id: UUID) -> List[dict]:
        """List all versions of library for framework (AC-01e support)"""
        libraries = self.library_repo.list_by_framework(framework_id)
        return [
            {
                "library_id": str(lib.library_id),
                "version": lib.version,
                "status": lib.status.value,
                "published_at": lib.published_at.isoformat() if lib.published_at else None,
            }
            for lib in libraries
        ]
