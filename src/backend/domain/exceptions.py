"""Domain exceptions"""


class SecureGateException(Exception):
    """Base exception for SecureGate"""
    pass


class PublishedLibraryImmutableException(SecureGateException):
    """Raised when attempting to modify a published control library"""
    def __init__(self, library_id: str):
        self.library_id = library_id
        super().__init__(f"Published library {library_id} cannot be modified")


class FrameworkNotFound(SecureGateException):
    """Raised when control framework not found"""
    def __init__(self, framework_id: str):
        self.framework_id = framework_id
        super().__init__(f"Control framework {framework_id} not found")


class ControlLibraryNotFound(SecureGateException):
    """Raised when control library not found"""
    def __init__(self, library_id: str):
        self.library_id = library_id
        super().__init__(f"Control library {library_id} not found")


class ControlNotFound(SecureGateException):
    """Raised when control not found"""
    def __init__(self, control_id: str):
        self.control_id = control_id
        super().__init__(f"Control {control_id} not found")


class InvalidAuditStateException(SecureGateException):
    """Raised when invalid audit state transition"""
    def __init__(self, current_state: str, requested_state: str):
        self.current_state = current_state
        self.requested_state = requested_state
        super().__init__(f"Cannot transition from {current_state} to {requested_state}")


class InvalidFindingStateException(SecureGateException):
    """Raised when invalid finding state transition"""
    def __init__(self, current_state: str, requested_state: str):
        self.current_state = current_state
        self.requested_state = requested_state
        super().__init__(f"Cannot transition finding from {current_state} to {requested_state}")


class SeparationOfDutiesViolationException(SecureGateException):
    """Raised when separation of duties rule violated"""
    def __init__(self, reason: str):
        self.reason = reason
        super().__init__(f"Separation of duties violation: {reason}")


class ClosedAuditImmutableException(SecureGateException):
    """Raised when attempting to modify a closed audit"""
    def __init__(self, audit_id: str):
        self.audit_id = audit_id
        super().__init__(f"Closed audit {audit_id} cannot be modified")
