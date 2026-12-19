"""SQLAlchemy database models"""
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, ForeignKey, Enum, Text, Boolean
from sqlalchemy.dialects.mysql import VARCHAR
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.types import TypeDecorator, BINARY
import uuid

from .domain.enums import ControlCategory, ControlSeverity, ControlLibraryStatus

Base = declarative_base()


class GUID(TypeDecorator):
    """Platform-independent GUID type"""
    impl = BINARY(16)
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is None:
            return None
        if isinstance(value, uuid.UUID):
            return value.bytes
        return uuid.UUID(value).bytes

    def process_result_value(self, value, dialect):
        if value is None:
            return None
        return uuid.UUID(bytes=value)


class ControlFrameworkModel(Base):
    """Control framework model"""
    __tablename__ = "control_frameworks"

    framework_id = Column(GUID, primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False, unique=True)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<ControlFramework {self.name}>"


class ControlLibraryModel(Base):
    """Control library model (versioned)"""
    __tablename__ = "control_libraries"

    library_id = Column(GUID, primary_key=True, default=uuid.uuid4)
    framework_id = Column(GUID, ForeignKey("control_frameworks.framework_id"), nullable=False)
    version = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    created_by = Column(GUID, nullable=False)
    published_at = Column(DateTime, nullable=True)

    __table_args__ = (
        {"mysql_charset": "utf8mb4"},
    )

    @property
    def status(self):
        return ControlLibraryStatus.PUBLISHED if self.published_at else ControlLibraryStatus.DRAFT

    @property
    def is_published(self):
        return self.published_at is not None

    def assert_not_published(self):
        if self.is_published:
            raise ValueError(f"Library {self.library_id} is published and cannot be modified")

    def __repr__(self):
        return f"<ControlLibrary v{self.version}>"


class ControlModel(Base):
    """Control model (immutable once published)"""
    __tablename__ = "controls"

    control_id = Column(String(255), primary_key=True)
    library_id = Column(GUID, ForeignKey("control_libraries.library_id"), nullable=False)
    category = Column(Enum(ControlCategory), nullable=False)
    description = Column(Text, nullable=False)
    default_severity = Column(Enum(ControlSeverity), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    published_at = Column(DateTime, nullable=True)

    __table_args__ = (
        {"mysql_charset": "utf8mb4"},
    )

    @property
    def is_published(self):
        return self.published_at is not None

    def __repr__(self):
        return f"<Control {self.control_id}>"


class AuditModel(Base):
    """Audit model"""
    __tablename__ = "audits"

    audit_id = Column(GUID, primary_key=True, default=uuid.uuid4)
    framework_id = Column(GUID, ForeignKey("control_frameworks.framework_id"), nullable=False)
    library_version_id = Column(GUID, ForeignKey("control_libraries.library_id"), nullable=False)
    auditor_id = Column(GUID, nullable=False)
    scope = Column(Text)
    target_end_date = Column(DateTime)
    state = Column(String(50), nullable=False, default="PLANNED")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    closed_at = Column(DateTime, nullable=True)

    __table_args__ = (
        {"mysql_charset": "utf8mb4"},
    )


class AuditStateTransitionModel(Base):
    """Audit state transition log (append-only)"""
    __tablename__ = "audit_state_transitions"

    transition_id = Column(GUID, primary_key=True, default=uuid.uuid4)
    audit_id = Column(GUID, ForeignKey("audits.audit_id"), nullable=False)
    from_state = Column(String(50), nullable=False)
    to_state = Column(String(50), nullable=False)
    actor_id = Column(GUID, nullable=False)
    reason = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)

    __table_args__ = (
        {"mysql_charset": "utf8mb4"},
    )


class FindingModel(Base):
    """Finding model"""
    __tablename__ = "findings"

    finding_id = Column(GUID, primary_key=True, default=uuid.uuid4)
    audit_id = Column(GUID, ForeignKey("audits.audit_id"), nullable=False)
    control_id = Column(String(255), ForeignKey("controls.control_id"), nullable=False)
    severity = Column(String(50), nullable=False)
    description = Column(Text, nullable=False)
    evidence_reference = Column(String(500))
    owner_id = Column(GUID, nullable=False)
    state = Column(String(50), nullable=False, default="OPEN")
    due_date = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    created_by = Column(GUID, nullable=False)

    __table_args__ = (
        {"mysql_charset": "utf8mb4"},
    )


class FindingStateTransitionModel(Base):
    """Finding state transition log (append-only)"""
    __tablename__ = "finding_state_transitions"

    transition_id = Column(GUID, primary_key=True, default=uuid.uuid4)
    finding_id = Column(GUID, ForeignKey("findings.finding_id"), nullable=False)
    from_state = Column(String(50), nullable=False)
    to_state = Column(String(50), nullable=False)
    actor_id = Column(GUID, nullable=False)
    comment = Column(Text)
    evidence_reference = Column(String(500))
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)

    __table_args__ = (
        {"mysql_charset": "utf8mb4"},
    )


class RemediationEvidenceModel(Base):
    """Remediation evidence model"""
    __tablename__ = "remediation_evidence"

    evidence_id = Column(GUID, primary_key=True, default=uuid.uuid4)
    finding_id = Column(GUID, ForeignKey("findings.finding_id"), nullable=False)
    file_id = Column(String(500), nullable=False)
    file_name = Column(String(500), nullable=False)
    file_size = Column(Integer)
    uploaded_by = Column(GUID, nullable=False)
    uploaded_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    evidence_type = Column(String(50))

    __table_args__ = (
        {"mysql_charset": "utf8mb4"},
    )


class RemediationApprovalModel(Base):
    """Remediation approval log (append-only)"""
    __tablename__ = "remediation_approvals"

    approval_id = Column(GUID, primary_key=True, default=uuid.uuid4)
    finding_id = Column(GUID, ForeignKey("findings.finding_id"), nullable=False)
    reviewer_id = Column(GUID, nullable=False)
    decision = Column(String(50), nullable=False)
    comment = Column(Text)
    approved_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    reason = Column(Text)

    __table_args__ = (
        {"mysql_charset": "utf8mb4"},
    )
