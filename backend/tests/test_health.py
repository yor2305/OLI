from fastapi.testclient import TestClient

from app.main import app
from app.modules.identity.application.dto.role_dto import RoleDTO
from app.modules.identity.presentation.routes import get_role_catalog_use_case


class FakeListRolesUseCase:
    def execute(self) -> list[RoleDTO]:
        from datetime import datetime, timezone
        from uuid import UUID

        return [
            RoleDTO(
                id=UUID("00000000-0000-0000-0000-000000000001"),
                code="STUDENT",
                name="Estudiante",
                description="Rol base para estudiantes",
                created_at=datetime(2026, 5, 31, tzinfo=timezone.utc),
            )
        ]


def test_healthcheck_returns_ok() -> None:
    client = TestClient(app)

    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "backend"}


def test_list_roles_returns_catalog() -> None:
    app.dependency_overrides[get_role_catalog_use_case] = FakeListRolesUseCase
    client = TestClient(app)

    response = client.get("/api/v1/identity/roles")

    app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()[0]["code"] == "STUDENT"
