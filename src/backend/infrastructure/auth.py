"""Authentication and authorization middleware (NFR-04)"""
from typing import Optional
from functools import wraps


class AuthContext:
    """Current user authentication context"""

    def __init__(self, user_email: str, role: str):
        self.user_email = user_email
        self.role = role


class AuthenticationMiddleware:
    """Authentication enforcement at controller layer (NFR-04)"""

    def __init__(self):
        self.current_user = None

    def set_current_user(self, user_email: str, role: str):
        """Set authenticated user context"""
        self.current_user = AuthContext(user_email, role)

    def get_current_user(self) -> Optional[AuthContext]:
        """Get current authenticated user"""
        return self.current_user

    def require_auth(self, func):
        """Decorator: require authentication"""
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not self.current_user:
                raise PermissionError("Authentication required")
            return func(*args, **kwargs)

        return wrapper

    def require_role(self, *allowed_roles):
        """Decorator: require specific role"""
        def decorator(func):
            @wraps(func)
            def wrapper(*args, **kwargs):
                if not self.current_user:
                    raise PermissionError("Authentication required")
                if self.current_user.role not in allowed_roles:
                    raise PermissionError(
                        f"Role {self.current_user.role} not permitted"
                    )
                return func(*args, **kwargs)

            return wrapper

        return decorator


class RoleBasedAccessControl:
    """RBAC enforcement at controller layer (NFR-04)"""

    def __init__(self, auth: AuthenticationMiddleware):
        self.auth = auth

    def can_access_finding(self, user_email: str, finding_owner: str) -> bool:
        """Check if user can access finding (owners see only own findings)"""
        user = self.auth.get_current_user()
        if not user:
            return False

        # Admin can access all
        if user.role == "ADMIN":
            return True

        # Auditor can access all
        if user.role == "AUDITOR":
            return True

        # Reviewer can access all
        if user.role == "REVIEWER":
            return True

        # Owner can only access own findings
        if user.role == "OWNER":
            return user.user_email == finding_owner

        return False

    def can_approve_remediation(
        self,
        user_email: str,
        finding_owner: str,
    ) -> bool:
        """Check separation of duties: owner cannot approve own finding"""
        user = self.auth.get_current_user()
        if not user:
            return False

        # Owner cannot approve own finding
        if user.role == "OWNER" and user.user_email == finding_owner:
            return False

        # Only reviewer or admin can approve
        if user.role not in ["REVIEWER", "ADMIN"]:
            return False

        return True

    def enforce_read_access(
        self,
        user_email: str,
        resource_owner: str,
    ):
        """Enforce scoped access: owners see only own resources"""
        if not self.can_access_finding(user_email, resource_owner):
            raise PermissionError(
                f"User {user_email} cannot access resource owned by {resource_owner}"
            )


# Global auth instances
auth_middleware = AuthenticationMiddleware()
rbac = RoleBasedAccessControl(auth_middleware)
