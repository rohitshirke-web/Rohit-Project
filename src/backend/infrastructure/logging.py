"""Structured logging with masking and correlation IDs (NFR-03, NFR-06)"""
import json
import logging
import re
from typing import Any, Dict
from uuid import uuid4


class SensitiveDataMasker:
    """Mask sensitive system details in logs (NFR-03)"""

    # Patterns for sensitive data
    PATTERNS = {
        "ip_address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
        "hostname": r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}",
        "credential": r"(?:password|api[_-]?key|secret|token)\s*=\s*[^\s]+",
        "asset_id": r"arn:aws:[^:]+:[^:]+:\d+:[^/\s]+",
        "database_url": r"(?:mysql|postgresql)://[^\s@]+@[^\s/]+/[^\s]+",
    }

    @staticmethod
    def mask_string(value: str) -> str:
        """Mask sensitive patterns in a string"""
        masked = value

        # Mask IP addresses
        masked = re.sub(
            SensitiveDataMasker.PATTERNS["ip_address"],
            "***MASKED_IP***",
            masked,
        )

        # Mask credentials
        masked = re.sub(
            SensitiveDataMasker.PATTERNS["credential"],
            "***MASKED***",
            masked,
            flags=re.IGNORECASE,
        )

        # Mask database URLs
        masked = re.sub(
            SensitiveDataMasker.PATTERNS["database_url"],
            "***MASKED_DB_URL***",
            masked,
        )

        return masked

    @staticmethod
    def mask_dict(data: Dict) -> Dict:
        """Recursively mask sensitive data in dictionary"""
        if not isinstance(data, dict):
            return data

        masked = {}
        for key, value in data.items():
            if isinstance(value, str):
                masked[key] = SensitiveDataMasker.mask_string(value)
            elif isinstance(value, dict):
                masked[key] = SensitiveDataMasker.mask_dict(value)
            elif isinstance(value, list):
                masked[key] = [
                    SensitiveDataMasker.mask_dict(item) if isinstance(item, dict)
                    else SensitiveDataMasker.mask_string(item) if isinstance(item, str)
                    else item
                    for item in value
                ]
            else:
                masked[key] = value

        return masked


class StructuredLogger:
    """Structured JSON logging with correlation IDs (NFR-06)"""

    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
        self.correlation_id = None

    def set_correlation_id(self, correlation_id: str = None):
        """Set or generate correlation ID for request tracing"""
        self.correlation_id = correlation_id or str(uuid4())

    def _build_log_entry(
        self,
        level: str,
        message: str,
        **kwargs
    ) -> Dict[str, Any]:
        """Build structured log entry with correlation and sensitive data masking"""
        entry = {
            "timestamp": __import__("datetime").datetime.utcnow().isoformat(),
            "level": level,
            "message": message,
            "correlation_id": self.correlation_id or str(uuid4()),
        }

        # Add structured fields (finding_id, audit_id, etc.)
        for key, value in kwargs.items():
            entry[key] = value

        # Mask sensitive data
        entry = SensitiveDataMasker.mask_dict(entry)
        return entry

    def info(self, message: str, **kwargs):
        """Log info level"""
        entry = self._build_log_entry("INFO", message, **kwargs)
        self.logger.info(json.dumps(entry))

    def error(self, message: str, **kwargs):
        """Log error level"""
        entry = self._build_log_entry("ERROR", message, **kwargs)
        self.logger.error(json.dumps(entry))

    def debug(self, message: str, **kwargs):
        """Log debug level"""
        entry = self._build_log_entry("DEBUG", message, **kwargs)
        self.logger.debug(json.dumps(entry))

    def warning(self, message: str, **kwargs):
        """Log warning level"""
        entry = self._build_log_entry("WARNING", message, **kwargs)
        self.logger.warning(json.dumps(entry))

    def audit_log(
        self,
        action: str,
        finding_id: str = None,
        audit_id: str = None,
        actor: str = None,
        **kwargs
    ):
        """Log audit trail with finding_id and audit_id (NFR-06)"""
        entry = {
            "timestamp": __import__("datetime").datetime.utcnow().isoformat(),
            "level": "AUDIT",
            "action": action,
            "finding_id": str(finding_id) if finding_id else None,
            "audit_id": str(audit_id) if audit_id else None,
            "actor": actor,
            "correlation_id": self.correlation_id or str(uuid4()),
        }

        entry.update(kwargs)
        entry = SensitiveDataMasker.mask_dict(entry)
        self.logger.info(json.dumps(entry))
