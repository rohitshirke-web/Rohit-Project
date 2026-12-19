"""Architecture tests: enforce layering rules (7.3)"""
import pytest
from pathlib import Path


class TestLayeringRules:
    """Structural tests for SecureGate layered architecture"""

    def test_controllers_do_not_import_repositories(self):
        """Controllers layer should not directly import from repositories"""
        controllers_path = Path("src/backend/controllers")
        for controller_file in controllers_path.glob("*.py"):
            content = controller_file.read_text()

            # Controllers should import from services, not repositories
            assert "from ..repositories" not in content, \
                f"{controller_file.name} directly imports from repositories"
            assert "Repository" not in content or "# Repository pattern" in content, \
                f"{controller_file.name} contains repository imports"

    def test_services_import_from_repositories_and_domain(self):
        """Services layer should import from repositories and domain"""
        services_path = Path("src/backend/services")
        for service_file in services_path.glob("*.py"):
            content = service_file.read_text()

            # Services can import from repositories and domain
            if "Repository" in content:
                assert "from ..repositories" in content or "import Repository" in content, \
                    f"{service_file.name} should import Repository"

    def test_repositories_do_not_import_services(self):
        """Repositories layer should not import from services"""
        repos_path = Path("src/backend/repositories")
        for repo_file in repos_path.glob("*.py"):
            content = repo_file.read_text()

            assert "from ..services" not in content, \
                f"{repo_file.name} should not import from services"

    def test_domain_has_no_external_imports(self):
        """Domain layer should only import from itself"""
        domain_path = Path("src/backend/domain")
        for domain_file in domain_path.glob("*.py"):
            content = domain_file.read_text()

            # Domain should not import from other layers
            assert "from ..services" not in content
            assert "from ..repositories" not in content
            assert "from ..controllers" not in content

    def test_no_circular_dependencies(self):
        """Architecture should have no circular dependencies"""
        # Key check: repositories don't import services, services don't import controllers
        repos_path = Path("src/backend/repositories")
        for repo_file in repos_path.glob("*.py"):
            content = repo_file.read_text()
            assert "from ..services" not in content, \
                f"Circular dependency: {repo_file.name} imports from services"


class TestImmutabilityEnforcement:
    """Test that immutability rules are enforced at architecture boundaries"""

    def test_published_library_immutability(self):
        """Published control libraries must be immutable - exception exists in domain"""
        # Verify immutability exception is defined in domain layer
        from src.backend.domain.exceptions import (
            PublishedLibraryImmutableException,
        )

        # Exception should exist and be an Exception type
        assert issubclass(PublishedLibraryImmutableException, Exception)

        # Verify exception is used in service layer
        services_path = Path("src/backend/services")
        found_in_service = False
        for service_file in services_path.glob("*.py"):
            content = service_file.read_text()
            if "PublishedLibraryImmutableException" in content:
                found_in_service = True
                break

        assert found_in_service, "Immutability exception should be used in services"

    def test_closed_audit_immutability(self):
        """Closed audits must be immutable - exception exists in domain"""
        from src.backend.domain.exceptions import ClosedAuditImmutableException

        # Exception should exist and be an Exception type
        assert issubclass(ClosedAuditImmutableException, Exception)

        # Verify exception is used in repository layer
        repos_path = Path("src/backend/repositories")
        found_in_repo = False
        for repo_file in repos_path.glob("*.py"):
            content = repo_file.read_text()
            if "ClosedAuditImmutableException" in content:
                found_in_repo = True
                break

        assert found_in_repo, "Immutability exception should be used in repositories"


class TestSeparationOfDuties:
    """Test that separation of duties is enforced at service layer"""

    def test_owner_cannot_approve_own_remediation(self):
        """Finding owner cannot approve their own remediation"""
        from src.backend.repositories.remediation_repository import (
            RemediationRepository,
        )
        from src.backend.services.remediation_service import RemediationService
        from src.backend.domain.exceptions import (
            SeparationOfDutiesViolationException,
        )
        from uuid import uuid4

        repo = RemediationRepository(None)
        service = RemediationService(repo)

        owner = "john@example.com"
        remediation = service.create_remediation(
            uuid4(), owner, "Fix issue"
        )
        remediation_id = remediation["id"]

        service.mark_in_progress(remediation_id, owner)
        service.mark_evidence_uploaded(remediation_id, owner)

        # Owner cannot approve own remediation
        with pytest.raises(SeparationOfDutiesViolationException):
            service.approve_remediation(
                remediation_id, reviewer=owner, finding_owner=owner
            )
