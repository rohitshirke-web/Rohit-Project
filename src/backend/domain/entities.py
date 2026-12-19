"""Domain entities for controls library"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from uuid import UUID

from .enums import ControlFramework, ControlCategory, ControlSeverity, ControlLibraryStatus


@dataclass
class ControlFrameworkEntity:
    """Control framework entity"""
    framework_id: UUID
    name: str
    description: str
    created_at: datetime

    @property
    def status(self) -> str:
        return "ACTIVE"


@dataclass
class ControlEntity:
    """Control entity (immutable once published)"""
    control_id: str
    library_id: UUID
    category: ControlCategory
    description: str
    default_severity: ControlSeverity
    created_at: datetime
    published_at: Optional[datetime] = None

    @property
    def is_published(self) -> bool:
        return self.published_at is not None

    def assert_not_published(self):
        if self.is_published:
            raise ValueError(f"Control {self.control_id} is published and cannot be modified")


@dataclass
class ControlLibraryEntity:
    """Control library entity (versioned, immutable when published)"""
    library_id: UUID
    framework_id: UUID
    version: int
    created_at: datetime
    created_by: UUID
    published_at: Optional[datetime] = None

    @property
    def status(self) -> ControlLibraryStatus:
        return ControlLibraryStatus.PUBLISHED if self.published_at else ControlLibraryStatus.DRAFT

    @property
    def is_published(self) -> bool:
        return self.published_at is not None

    def assert_not_published(self):
        if self.is_published:
            raise ValueError(f"Library {self.library_id} is published and cannot be modified")
