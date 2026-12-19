"""User management and RBAC tests (AC-10)"""
import pytest
from uuid import uuid4

from src.backend.services.user_management_service import (
    UserManagementService,
    UserRole,
)


class TestCreateUser:
    """AC-10a: User account creation with role assignment"""

    def test_create_user_ac10a(self):
        """Create user with ADMIN role"""
        service = UserManagementService()

        user = service.create_user(
            "admin@example.com", "Admin User", UserRole.ADMIN.value
        )

        assert user["email"] == "admin@example.com"
        assert user["full_name"] == "Admin User"
        assert user["role"] == UserRole.ADMIN.value
        assert user["is_active"] is True

    def test_create_user_all_roles_ac10a(self):
        """Create users with all role types"""
        service = UserManagementService()

        for role in UserRole:
            user = service.create_user(
                f"{role.value.lower()}@example.com",
                f"{role.value} User",
                role.value,
            )
            assert user["role"] == role.value

    def test_create_duplicate_user_fails_ac10a(self):
        """Cannot create duplicate user"""
        service = UserManagementService()

        service.create_user(
            "user@example.com", "User One", UserRole.OWNER.value
        )

        with pytest.raises(ValueError, match="already exists"):
            service.create_user(
                "user@example.com", "User Two", UserRole.AUDITOR.value
            )


class TestAssignFindingOwner:
    """AC-10b: Finding owner assignment"""

    def test_assign_finding_owner_ac10b(self):
        """Assign OWNER role user as finding owner"""
        service = UserManagementService()

        service.create_user("owner@example.com", "Owner", UserRole.OWNER.value)

        finding_id = uuid4()
        updated = service.assign_finding_owner(finding_id, "owner@example.com")

        assert finding_id in updated["assigned_findings"]

    def test_assign_finding_owner_admin_ac10b(self):
        """ADMIN can be assigned as finding owner"""
        service = UserManagementService()

        service.create_user("admin@example.com", "Admin", UserRole.ADMIN.value)

        finding_id = uuid4()
        updated = service.assign_finding_owner(finding_id, "admin@example.com")

        assert finding_id in updated["assigned_findings"]

    def test_assign_finding_owner_to_auditor_fails_ac10b(self):
        """AUDITOR cannot be assigned as finding owner"""
        service = UserManagementService()

        service.create_user(
            "auditor@example.com", "Auditor", UserRole.AUDITOR.value
        )

        finding_id = uuid4()
        with pytest.raises(ValueError, match="cannot be assigned as owner"):
            service.assign_finding_owner(finding_id, "auditor@example.com")


class TestAssignReviewer:
    """AC-10c: Remediation reviewer assignment"""

    def test_assign_remediation_reviewer_ac10c(self):
        """Assign REVIEWER role user as reviewer"""
        service = UserManagementService()

        service.create_user(
            "reviewer@example.com", "Reviewer", UserRole.REVIEWER.value
        )

        remediation_id = uuid4()
        updated = service.assign_remediation_reviewer(
            remediation_id, "reviewer@example.com"
        )

        assert remediation_id in updated["assigned_remediations"]

    def test_assign_remediation_reviewer_admin_ac10c(self):
        """ADMIN can be assigned as reviewer"""
        service = UserManagementService()

        service.create_user("admin@example.com", "Admin", UserRole.ADMIN.value)

        remediation_id = uuid4()
        updated = service.assign_remediation_reviewer(
            remediation_id, "admin@example.com"
        )

        assert remediation_id in updated["assigned_remediations"]

    def test_assign_remediation_reviewer_to_owner_fails_ac10c(self):
        """OWNER cannot be assigned as reviewer"""
        service = UserManagementService()

        service.create_user("owner@example.com", "Owner", UserRole.OWNER.value)

        remediation_id = uuid4()
        with pytest.raises(ValueError, match="cannot be assigned as reviewer"):
            service.assign_remediation_reviewer(
                remediation_id, "owner@example.com"
            )


class TestPermissionEnforcement:
    """AC-10d: Permission enforcement based on role"""

    def test_admin_can_approve_remediation_ac10d(self):
        """ADMIN role has approve_remediation permission"""
        service = UserManagementService()

        service.create_user("admin@example.com", "Admin", UserRole.ADMIN.value)

        can_approve = service.can_perform_action(
            "admin@example.com", "approve_remediation"
        )
        assert can_approve is True

    def test_owner_cannot_approve_remediation_ac10d(self):
        """OWNER role lacks approve_remediation permission"""
        service = UserManagementService()

        service.create_user("owner@example.com", "Owner", UserRole.OWNER.value)

        can_approve = service.can_perform_action(
            "owner@example.com", "approve_remediation"
        )
        assert can_approve is False

    def test_auditor_can_view_all_findings_ac10d(self):
        """AUDITOR role has view_all_findings permission"""
        service = UserManagementService()

        service.create_user(
            "auditor@example.com", "Auditor", UserRole.AUDITOR.value
        )

        can_view = service.can_perform_action(
            "auditor@example.com", "view_all_findings"
        )
        assert can_view is True

    def test_inactive_user_no_permissions_ac10d(self):
        """Deactivated user has no permissions"""
        service = UserManagementService()

        service.create_user("user@example.com", "User", UserRole.ADMIN.value)
        service.deactivate_user("user@example.com")

        can_do_anything = service.can_perform_action(
            "user@example.com", "approve_remediation"
        )
        assert can_do_anything is False


class TestAuthorizationEnforcement:
    """AC-10e: Authorization enforcement at request boundary"""

    def test_enforce_permission_allowed_ac10e(self):
        """Allowed action passes without error"""
        service = UserManagementService()

        service.create_user("admin@example.com", "Admin", UserRole.ADMIN.value)

        # Should not raise
        service.enforce_permission("admin@example.com", "approve_remediation")

    def test_enforce_permission_denied_ac10e(self):
        """Denied action raises PermissionError"""
        service = UserManagementService()

        service.create_user("owner@example.com", "Owner", UserRole.OWNER.value)

        with pytest.raises(PermissionError, match="not permitted"):
            service.enforce_permission(
                "owner@example.com", "approve_remediation"
            )


class TestUserPermissions:
    """AC-10f: User permission summary"""

    def test_get_user_permissions_admin_ac10f(self):
        """ADMIN role has 8 permissions"""
        service = UserManagementService()

        service.create_user("admin@example.com", "Admin", UserRole.ADMIN.value)

        permissions = service.get_user_permissions("admin@example.com")

        assert permissions["create_audit"] is True
        assert permissions["manage_users"] is True
        assert permissions["approve_remediation"] is True
        assert len([p for p in permissions.values() if p]) == 8

    def test_get_user_permissions_owner_ac10f(self):
        """OWNER role has 4 permissions"""
        service = UserManagementService()

        service.create_user("owner@example.com", "Owner", UserRole.OWNER.value)

        permissions = service.get_user_permissions("owner@example.com")

        assert permissions["view_own_findings"] is True
        assert permissions["submit_remediation"] is True
        assert permissions.get("approve_remediation", False) is False
        assert len([p for p in permissions.values() if p]) == 4


class TestUserLifecycle:
    """AC-10g, AC-10h: User lifecycle - deactivation and reactivation"""

    def test_deactivate_user_ac10g(self):
        """Deactivate user account"""
        service = UserManagementService()

        service.create_user("user@example.com", "User", UserRole.OWNER.value)

        deactivated = service.deactivate_user("user@example.com")

        assert deactivated["is_active"] is False

    def test_reactivate_user_ac10h(self):
        """Reactivate user account"""
        service = UserManagementService()

        service.create_user("user@example.com", "User", UserRole.OWNER.value)
        service.deactivate_user("user@example.com")

        reactivated = service.reactivate_user("user@example.com")

        assert reactivated["is_active"] is True

    def test_deactivated_user_cannot_act_ac10g(self):
        """Deactivated user cannot perform any action"""
        service = UserManagementService()

        service.create_user("admin@example.com", "Admin", UserRole.ADMIN.value)
        service.deactivate_user("admin@example.com")

        can_act = service.can_perform_action(
            "admin@example.com", "approve_remediation"
        )
        assert can_act is False


class TestUserWorkload:
    """AC-10i: User workload metrics"""

    def test_get_user_workload_ac10i(self):
        """Track assigned findings and remediations"""
        service = UserManagementService()

        service.create_user("owner@example.com", "Owner", UserRole.OWNER.value)
        service.create_user(
            "reviewer@example.com", "Reviewer", UserRole.REVIEWER.value
        )

        finding_id1 = uuid4()
        finding_id2 = uuid4()
        remediation_id1 = uuid4()

        service.assign_finding_owner(finding_id1, "owner@example.com")
        service.assign_finding_owner(finding_id2, "owner@example.com")
        service.assign_remediation_reviewer(remediation_id1, "reviewer@example.com")

        workload = service.get_user_workload("reviewer@example.com")

        assert workload["assigned_findings"] == 0
        assert workload["assigned_remediations"] == 1
        assert workload["total_assignments"] == 1


class TestRoleBasedAccess:
    """AC-10 integration: Comprehensive RBAC scenarios"""

    def test_all_roles_have_role_permissions_ac10_integration(self):
        """Every role has permission matrix defined"""
        service = UserManagementService()

        for role in UserRole:
            permissions = service.role_permissions.get(role.value)
            assert permissions is not None
            assert len(permissions) > 0

    def test_auditor_cannot_manage_users_ac10_integration(self):
        """Auditor cannot perform admin actions"""
        service = UserManagementService()

        service.create_user(
            "auditor@example.com", "Auditor", UserRole.AUDITOR.value
        )

        assert (
            service.can_perform_action(
                "auditor@example.com", "manage_users"
            )
            is False
        )
        assert (
            service.can_perform_action(
                "auditor@example.com", "delete_audit"
            )
            is False
        )

    def test_reviewer_cannot_create_audits_ac10_integration(self):
        """Reviewer focused on approval workflows only"""
        service = UserManagementService()

        service.create_user(
            "reviewer@example.com", "Reviewer", UserRole.REVIEWER.value
        )

        assert (
            service.can_perform_action(
                "reviewer@example.com", "create_audit"
            )
            is False
        )
        assert (
            service.can_perform_action(
                "reviewer@example.com", "approve_remediation"
            )
            is True
        )

    def test_list_users_by_role_ac10_integration(self):
        """Query users by role"""
        service = UserManagementService()

        service.create_user("admin1@example.com", "Admin 1", UserRole.ADMIN.value)
        service.create_user("admin2@example.com", "Admin 2", UserRole.ADMIN.value)
        service.create_user("owner@example.com", "Owner", UserRole.OWNER.value)

        admins = service.list_users_by_role(UserRole.ADMIN.value)
        assert len(admins) == 2
        assert all(u["role"] == UserRole.ADMIN.value for u in admins)

        owners = service.list_users_by_role(UserRole.OWNER.value)
        assert len(owners) == 1
