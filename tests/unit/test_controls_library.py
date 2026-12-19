"""Unit tests for controls library (AC-01)"""
import pytest
from uuid import UUID, uuid4
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from src.backend.models import Base
from src.backend.services.controls_library_service import ControlLibraryService
from src.backend.domain.enums import ControlCategory, ControlSeverity
from src.backend.domain.exceptions import (
    PublishedLibraryImmutableException,
    FrameworkNotFound,
    ControlLibraryNotFound,
)


@pytest.fixture
def db_session() -> Session:
    """Create in-memory SQLite database for testing"""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()


class TestControlFrameworkCreation:
    """AC-01a: Create control framework"""

    def test_create_control_framework_ac01a(self, db_session: Session):
        """Admin can create a control framework with name and description."""
        service = ControlLibraryService(db_session)

        result = service.create_framework(
            name="ISO 27001",
            description="Information Security Management"
        )

        assert result["name"] == "ISO 27001"
        assert result["description"] == "Information Security Management"
        assert result["status"] == "ACTIVE"
        assert "framework_id" in result
        assert "created_at" in result


class TestDraftLibraryCreation:
    """AC-01b: Create draft control library"""

    def test_create_draft_library_ac01b(self, db_session: Session):
        """Admin can create a control library. Library enters DRAFT state; controls can be added."""
        service = ControlLibraryService(db_session)

        framework = service.create_framework(
            name="ISO 27001",
            description="Info Sec"
        )
        framework_id = UUID(framework["framework_id"])

        library = service.create_library(
            framework_id=framework_id,
            created_by=uuid4()
        )

        assert library["status"] == "DRAFT"
        assert library["version"] == 1
        assert library["published_at"] is None
        assert "library_id" in library


class TestAddControlToDraftLibrary:
    """AC-01c: Add controls to library (draft)"""

    def test_add_control_to_draft_library_ac01c(self, db_session: Session):
        """Admin can add controls to a DRAFT library."""
        service = ControlLibraryService(db_session)

        framework = service.create_framework("ISO 27001", "Info Sec")
        framework_id = UUID(framework["framework_id"])
        library = service.create_library(framework_id, uuid4())
        library_id = UUID(library["library_id"])

        control = service.add_control_to_library(
            library_id=library_id,
            control_id="A.5.1",
            category=ControlCategory.ACCESS_CONTROL.value,
            description="User access control",
            default_severity=ControlSeverity.HIGH.value,
        )

        assert control["control_id"] == "A.5.1"
        assert control["category"] == ControlCategory.ACCESS_CONTROL.value
        assert control["default_severity"] == ControlSeverity.HIGH.value
        assert control["published_at"] is None


class TestPublishLibraryImmutability:
    """AC-01d: Publish control library (immutable)"""

    def test_publish_library_immutable_ac01d(self, db_session: Session):
        """Admin publishes a DRAFT library. Published versions are immutable."""
        service = ControlLibraryService(db_session)

        framework = service.create_framework("ISO 27001", "Info Sec")
        framework_id = UUID(framework["framework_id"])
        library = service.create_library(framework_id, uuid4())
        library_id = UUID(library["library_id"])

        service.add_control_to_library(
            library_id,
            "A.5.1",
            ControlCategory.ACCESS_CONTROL.value,
            "User access control",
            ControlSeverity.HIGH.value,
        )

        published = service.publish_library(library_id)

        assert published["status"] == "PUBLISHED"
        assert published["published_at"] is not None

        with pytest.raises(ValueError):
            service.add_control_to_library(
                library_id,
                "A.5.2",
                ControlCategory.ACCESS_CONTROL.value,
                "More controls",
                ControlSeverity.HIGH.value,
            )


class TestCreateNewLibraryVersion:
    """AC-01e: Create new version for updates"""

    def test_create_new_library_version_ac01e(self, db_session: Session):
        """When updates are needed, admin creates a new library version (v2)."""
        service = ControlLibraryService(db_session)

        framework = service.create_framework("ISO 27001", "Info Sec")
        framework_id = UUID(framework["framework_id"])

        lib_v1 = service.create_library(framework_id, uuid4())
        service.publish_library(UUID(lib_v1["library_id"]))

        lib_v2 = service.create_library(framework_id, uuid4())

        assert lib_v2["version"] == 2
        assert lib_v2["status"] == "DRAFT"
        assert lib_v2["published_at"] is None

        service.add_control_to_library(
            UUID(lib_v2["library_id"]),
            "A.5.1",
            ControlCategory.ACCESS_CONTROL.value,
            "New control in v2",
            ControlSeverity.HIGH.value,
        )


class TestRetrievePublishedControls:
    """AC-01f: Retrieve controls by framework"""

    def test_retrieve_controls_by_framework_ac01f(self, db_session: Session):
        """Auditor can retrieve all published controls for a framework (latest version)."""
        service = ControlLibraryService(db_session)

        framework = service.create_framework("ISO 27001", "Info Sec")
        framework_id = UUID(framework["framework_id"])

        library = service.create_library(framework_id, uuid4())
        library_id = UUID(library["library_id"])

        service.add_control_to_library(
            library_id,
            "A.5.1",
            ControlCategory.ACCESS_CONTROL.value,
            "User access",
            ControlSeverity.HIGH.value,
        )
        service.add_control_to_library(
            library_id,
            "A.5.2",
            ControlCategory.ACCESS_CONTROL.value,
            "Privilege management",
            ControlSeverity.CRITICAL.value,
        )

        service.publish_library(library_id)

        result = service.get_published_controls_by_framework(framework_id)

        assert result["library_version"] == 1
        assert len(result["controls"]) == 2
        assert result["controls"][0]["control_id"] == "A.5.1"
        assert result["controls"][1]["control_id"] == "A.5.2"
