"""User management and role-based access control service layer"""
from typing import List, Optional
from uuid import UUID
from enum import Enum


class UserRole(str, Enum):
    """Available user roles"""
    ADMIN = "ADMIN"
    AUDITOR = "AUDITOR"
    OWNER = "OWNER"
    REVIEWER = "REVIEWER"


class UserManagementService:
    """Service for user management and RBAC"""

    def __init__(self):
        self.users = {}  # In-memory store: email → user dict
        self.role_permissions = self._init_role_permissions()

    def _init_role_permissions(self) -> dict:
        """Define role-based access control matrix"""
        return {
            UserRole.ADMIN: {
                "create_audit": True,
                "edit_audit": True,
                "delete_audit": True,
                "manage_users": True,
                "view_all_findings": True,
                "approve_remediation": True,
                "escalate_findings": True,
                "export_reports": True,
            },
            UserRole.AUDITOR: {
                "create_audit": True,
                "edit_audit": True,
                "view_all_findings": True,
                "record_findings": True,
                "export_reports": True,
            },
            UserRole.OWNER: {
                "view_own_findings": True,
                "submit_remediation": True,
                "upload_evidence": True,
                "view_own_audits": True,
            },
            UserRole.REVIEWER: {
                "view_all_findings": True,
                "approve_remediation": True,
                "reject_remediation": True,
                "escalate_findings": True,
            },
        }

    def create_user(
        self,
        email: str,
        full_name: str,
        role: str,
    ) -> dict:
        """Create new user with role assignment

        AC-10a: User account creation with role assignment

        Args:
            email: User email
            full_name: User's full name
            role: One of ADMIN, AUDITOR, OWNER, REVIEWER

        Returns:
            User dict with assigned role
        """
        if email in self.users:
            raise ValueError(f"User {email} already exists")

        if role not in [r.value for r in UserRole]:
            raise ValueError(f"Invalid role: {role}")

        user = {
            "email": email,
            "full_name": full_name,
            "role": role,
            "is_active": True,
            "created_at": __import__("datetime").datetime.utcnow(),
            "last_login": None,
            "assigned_findings": [],
            "assigned_remediations": [],
        }
        self.users[email] = user
        return user

    def assign_finding_owner(
        self,
        finding_id: UUID,
        owner_email: str,
    ) -> dict:
        """Assign finding owner for remediation

        AC-10b: Finding owner assignment (must have OWNER or ADMIN role)

        Args:
            finding_id: UUID of finding
            owner_email: Email of assigned owner

        Returns:
            Updated user record
        """
        if owner_email not in self.users:
            raise ValueError(f"User {owner_email} not found")

        user = self.users[owner_email]

        if user["role"] not in [UserRole.OWNER.value, UserRole.ADMIN.value]:
            raise ValueError(
                f"User with role {user['role']} cannot be assigned as owner"
            )

        user["assigned_findings"].append(finding_id)
        return user

    def assign_remediation_reviewer(
        self,
        remediation_id: UUID,
        reviewer_email: str,
    ) -> dict:
        """Assign remediation reviewer

        AC-10c: Reviewer assignment (must have REVIEWER or ADMIN role)

        Args:
            remediation_id: UUID of remediation
            reviewer_email: Email of assigned reviewer

        Returns:
            Updated user record
        """
        if reviewer_email not in self.users:
            raise ValueError(f"User {reviewer_email} not found")

        user = self.users[reviewer_email]

        if user["role"] not in [
            UserRole.REVIEWER.value,
            UserRole.ADMIN.value,
        ]:
            raise ValueError(
                f"User with role {user['role']} cannot be assigned as reviewer"
            )

        user["assigned_remediations"].append(remediation_id)
        return user

    def can_perform_action(
        self,
        user_email: str,
        action: str,
    ) -> bool:
        """Check if user can perform action

        AC-10d: Permission enforcement based on role

        Args:
            user_email: User email
            action: Action name (e.g., 'approve_remediation')

        Returns:
            True if user has permission, False otherwise
        """
        if user_email not in self.users:
            return False

        user = self.users[user_email]
        if not user["is_active"]:
            return False

        role = user["role"]
        permissions = self.role_permissions.get(role, {})
        return permissions.get(action, False)

    def enforce_permission(
        self,
        user_email: str,
        action: str,
    ) -> None:
        """Enforce permission or raise exception

        AC-10e: Authorization enforcement at request boundary

        Args:
            user_email: User email
            action: Action name

        Raises:
            PermissionError if user lacks permission
        """
        if not self.can_perform_action(user_email, action):
            raise PermissionError(
                f"User {user_email} not permitted to perform '{action}'"
            )

    def get_user_permissions(self, user_email: str) -> dict:
        """Get all permissions for user

        AC-10f: User permission summary

        Args:
            user_email: User email

        Returns:
            Dict of action → allowed
        """
        if user_email not in self.users:
            raise ValueError(f"User {user_email} not found")

        user = self.users[user_email]
        role = user["role"]
        return self.role_permissions.get(role, {})

    def deactivate_user(self, user_email: str) -> dict:
        """Deactivate user account

        AC-10g: User lifecycle - deactivation

        Args:
            user_email: Email of user to deactivate

        Returns:
            Updated user record
        """
        if user_email not in self.users:
            raise ValueError(f"User {user_email} not found")

        user = self.users[user_email]
        user["is_active"] = False
        return user

    def reactivate_user(self, user_email: str) -> dict:
        """Reactivate user account

        AC-10h: User lifecycle - reactivation

        Args:
            user_email: Email of user to reactivate

        Returns:
            Updated user record
        """
        if user_email not in self.users:
            raise ValueError(f"User {user_email} not found")

        user = self.users[user_email]
        user["is_active"] = True
        return user

    def get_user(self, user_email: str) -> dict:
        """Get user record"""
        if user_email not in self.users:
            raise ValueError(f"User {user_email} not found")
        return self.users[user_email]

    def list_users_by_role(self, role: str) -> List[dict]:
        """Get all users with specific role"""
        return [
            u for u in self.users.values()
            if u["role"] == role and u["is_active"]
        ]

    def get_user_workload(self, user_email: str) -> dict:
        """Get user's assigned work (findings + remediations)

        AC-10i: User workload metrics

        Args:
            user_email: User email

        Returns:
            Workload summary
        """
        user = self.get_user(user_email)
        return {
            "email": user_email,
            "role": user["role"],
            "assigned_findings": len(user["assigned_findings"]),
            "assigned_remediations": len(user["assigned_remediations"]),
            "total_assignments": (
                len(user["assigned_findings"])
                + len(user["assigned_remediations"])
            ),
        }
