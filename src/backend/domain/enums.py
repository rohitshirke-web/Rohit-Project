"""Domain enums"""
from enum import Enum


class ControlFramework(str, Enum):
    """Supported compliance frameworks"""
    ISO_27001 = "ISO 27001"
    SOC_2 = "SOC 2"
    CIS = "CIS"


class ControlCategory(str, Enum):
    """Control categories"""
    ACCESS_CONTROL = "Access Control"
    ENCRYPTION = "Encryption"
    LOGGING = "Logging"
    INCIDENT_RESPONSE = "Incident Response"
    CHANGE_MANAGEMENT = "Change Management"
    VULNERABILITY_MANAGEMENT = "Vulnerability Management"
    POLICY_AND_PROCEDURES = "Policy and Procedures"
    BUSINESS_CONTINUITY = "Business Continuity"


class ControlSeverity(str, Enum):
    """Control severity levels"""
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class ControlLibraryStatus(str, Enum):
    """Control library status"""
    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"
