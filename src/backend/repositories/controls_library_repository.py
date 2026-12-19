"""Controls library repository layer"""
from typing import List, Optional
from uuid import UUID
from sqlalchemy.orm import Session
from sqlalchemy import and_

from ..models import ControlFrameworkModel, ControlLibraryModel, ControlModel
from ..domain.exceptions import FrameworkNotFound, ControlLibraryNotFound, ControlNotFound


class ControlFrameworkRepository:
    """Repository for control frameworks"""

    def __init__(self, session: Session):
        self.session = session

    def create(self, name: str, description: str) -> ControlFrameworkModel:
        """Create a new control framework"""
        framework = ControlFrameworkModel(name=name, description=description)
        self.session.add(framework)
        self.session.commit()
        return framework

    def get_by_id(self, framework_id: UUID) -> ControlFrameworkModel:
        """Get framework by ID"""
        framework = self.session.query(ControlFrameworkModel).filter(
            ControlFrameworkModel.framework_id == framework_id
        ).first()
        if not framework:
            raise FrameworkNotFound(str(framework_id))
        return framework

    def list_all(self) -> List[ControlFrameworkModel]:
        """List all frameworks"""
        return self.session.query(ControlFrameworkModel).all()


class ControlLibraryRepository:
    """Repository for control libraries (versioned)"""

    def __init__(self, session: Session):
        self.session = session

    def create(self, framework_id: UUID, created_by: UUID) -> ControlLibraryModel:
        """Create a new draft control library"""
        latest_version = self.session.query(ControlLibraryModel).filter(
            ControlLibraryModel.framework_id == framework_id
        ).order_by(ControlLibraryModel.version.desc()).first()

        version = (latest_version.version + 1) if latest_version else 1
        library = ControlLibraryModel(
            framework_id=framework_id,
            version=version,
            created_by=created_by
        )
        self.session.add(library)
        self.session.commit()
        return library

    def get_by_id(self, library_id: UUID) -> ControlLibraryModel:
        """Get library by ID"""
        library = self.session.query(ControlLibraryModel).filter(
            ControlLibraryModel.library_id == library_id
        ).first()
        if not library:
            raise ControlLibraryNotFound(str(library_id))
        return library

    def get_latest_published_by_framework(self, framework_id: UUID) -> Optional[ControlLibraryModel]:
        """Get latest published library for framework"""
        return self.session.query(ControlLibraryModel).filter(
            and_(
                ControlLibraryModel.framework_id == framework_id,
                ControlLibraryModel.published_at.isnot(None)
            )
        ).order_by(ControlLibraryModel.version.desc()).first()

    def publish(self, library_id: UUID) -> ControlLibraryModel:
        """Publish a control library"""
        from datetime import datetime
        library = self.get_by_id(library_id)
        library.published_at = datetime.utcnow()
        self.session.commit()
        return library

    def list_by_framework(self, framework_id: UUID) -> List[ControlLibraryModel]:
        """List all versions of library for framework"""
        return self.session.query(ControlLibraryModel).filter(
            ControlLibraryModel.framework_id == framework_id
        ).order_by(ControlLibraryModel.version).all()


class ControlRepository:
    """Repository for controls (immutable when published)"""

    def __init__(self, session: Session):
        self.session = session

    def create(self, control_id: str, library_id: UUID, category: str,
               description: str, default_severity: str) -> ControlModel:
        """Create a new control in draft library"""
        control = ControlModel(
            control_id=control_id,
            library_id=library_id,
            category=category,
            description=description,
            default_severity=default_severity
        )
        self.session.add(control)
        self.session.commit()
        return control

    def get_by_id(self, control_id: str) -> ControlModel:
        """Get control by ID"""
        control = self.session.query(ControlModel).filter(
            ControlModel.control_id == control_id
        ).first()
        if not control:
            raise ControlNotFound(control_id)
        return control

    def list_by_library(self, library_id: UUID) -> List[ControlModel]:
        """List all controls in library"""
        return self.session.query(ControlModel).filter(
            ControlModel.library_id == library_id
        ).all()

    def publish_all_in_library(self, library_id: UUID) -> None:
        """Publish all controls in library"""
        from datetime import datetime
        controls = self.list_by_library(library_id)
        for control in controls:
            control.published_at = datetime.utcnow()
        self.session.commit()
