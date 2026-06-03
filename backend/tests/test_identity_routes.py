from datetime import datetime, timezone
from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app
from app.modules.identity.application.dto.session_dto import SessionDTO
from app.modules.identity.application.dto.user_dto import UserDTO
from app.modules.identity.domain.entities import UserStatus
from app.modules.identity.presentation.routes import (
    get_authenticate_use_case,
    get_create_user_use_case,
    get_end_session_use_case,
    get_list_active_sessions_by_user_use_case,
    get_list_users_use_case,
    get_update_user_status_use_case,
    get_user_use_case,
)
from tests.helpers import override_auth_admin, override_auth_student, VALID_SESSION_HEADER


class FakeCreateUserUseCase:
    def execute(self, dto, *, allow_privileged_roles=True):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        return UserDTO(
            id=UUID("11111111-1111-1111-1111-111111111111"),
            full_name=dto.full_name,
            email=dto.email,
            status=UserStatus.ACTIVE,
            role_id=dto.role_id,
            created_at=now,
            updated_at=now,
        )


class FakeListUsersUseCase:
    def execute(self, *, offset: int = 0, limit: int = 50, status=None):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        users = [
            UserDTO(
                id=UUID("11111111-1111-1111-1111-111111111111"),
                full_name="Ada Lovelace",
                email="ada@example.com",
                status=UserStatus.ACTIVE,
                role_id=UUID("00000000-0000-0000-0000-000000000001"),
                created_at=now,
                updated_at=now,
            )
        ]
        if status is not None:
            users = [u for u in users if u.status == status]
        return users[offset : offset + limit]


class FakeAuthenticateUseCase:
    def execute(self, email: str, password: str):
        return SessionDTO(
            id=UUID("22222222-2222-2222-2222-222222222222"),
            user_id=UUID("11111111-1111-1111-1111-111111111111"),
            started_at=datetime(2026, 6, 1, tzinfo=timezone.utc),
            ended_at=None,
            is_active=True,
        )


class FakeEndSessionUseCase:
    def execute(self, session_id: UUID):
        return SessionDTO(
            id=session_id,
            user_id=UUID("11111111-1111-1111-1111-111111111111"),
            started_at=datetime(2026, 6, 1, tzinfo=timezone.utc),
            ended_at=datetime(2026, 6, 1, 0, 1, tzinfo=timezone.utc),
            is_active=False,
        )


class FakeListActiveSessionsByUserUseCase:
    def execute(self, user_id: UUID):
        return [
            SessionDTO(
                id=UUID("33333333-3333-3333-3333-333333333333"),
                user_id=user_id,
                started_at=datetime(2026, 6, 1, tzinfo=timezone.utc),
                ended_at=None,
                is_active=True,
            )
        ]


class FakeUpdateUserStatusUseCase:
    def execute(self, *, user_id: UUID, status: UserStatus):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        return UserDTO(
            id=user_id,
            full_name="Ada Lovelace",
            email="ada@example.com",
            status=status,
            role_id=UUID("00000000-0000-0000-0000-000000000001"),
            created_at=now,
            updated_at=now,
        )


def test_create_user_endpoint_returns_201() -> None:
    app.dependency_overrides[get_create_user_use_case] = FakeCreateUserUseCase
    client = TestClient(app)

    payload = {
        "full_name": "Ada Lovelace",
        "email": "ada@example.com",
        "password": "secret123",
        "role_id": "00000000-0000-0000-0000-000000000001",
    }
    response = client.post("/api/v1/identity/users", json=payload)

    app.dependency_overrides.clear()

    assert response.status_code == 201
    assert response.json()["email"] == "ada@example.com"


def test_create_user_endpoint_validates_email() -> None:
    app.dependency_overrides[get_create_user_use_case] = FakeCreateUserUseCase
    client = TestClient(app)

    payload = {
        "full_name": "Ada Lovelace",
        "email": "invalid-email",
        "password": "secret123",
        "role_id": "00000000-0000-0000-0000-000000000001",
    }
    response = client.post("/api/v1/identity/users", json=payload)

    app.dependency_overrides.clear()

    assert response.status_code == 422


def test_create_user_endpoint_validates_password_length() -> None:
    app.dependency_overrides[get_create_user_use_case] = FakeCreateUserUseCase
    client = TestClient(app)

    payload = {
        "full_name": "Ada Lovelace",
        "email": "ada@example.com",
        "password": "short",
        "role_id": "00000000-0000-0000-0000-000000000001",
    }
    response = client.post("/api/v1/identity/users", json=payload)

    app.dependency_overrides.clear()

    assert response.status_code == 422


def test_list_users_endpoint_returns_users() -> None:
    app.dependency_overrides[get_list_users_use_case] = FakeListUsersUseCase
    override_auth_admin()
    client = TestClient(app)

    response = client.get("/api/v1/identity/users?offset=0&limit=10&status=ACTIVE", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()[0]["full_name"] == "Ada Lovelace"


def test_login_and_end_session_endpoints() -> None:
    app.dependency_overrides[get_authenticate_use_case] = FakeAuthenticateUseCase
    app.dependency_overrides[get_end_session_use_case] = FakeEndSessionUseCase
    override_auth_student()
    client = TestClient(app)

    login_response = client.post(
        "/api/v1/identity/sessions",
        json={"email": "ada@example.com", "password": "secret123"},
    )
    end_response = client.post(
        "/api/v1/identity/sessions/22222222-2222-2222-2222-222222222222/end",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()

    assert login_response.status_code == 200
    assert login_response.json()["is_active"] is True
    assert end_response.status_code == 200
    assert end_response.json()["is_active"] is False


def test_list_active_sessions_by_user_endpoint_returns_active_sessions() -> None:
    app.dependency_overrides[get_list_active_sessions_by_user_use_case] = (
        FakeListActiveSessionsByUserUseCase
    )
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        "/api/v1/identity/users/11111111-1111-1111-1111-111111111111/sessions/active",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["is_active"] is True


def test_update_user_status_endpoint_updates_status() -> None:
    app.dependency_overrides[get_update_user_status_use_case] = FakeUpdateUserStatusUseCase
    override_auth_admin()
    client = TestClient(app)

    response = client.patch(
        "/api/v1/identity/users/11111111-1111-1111-1111-111111111111/status",
        json={"status": "BLOCKED"},
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()["status"] == "BLOCKED"


def test_update_user_status_endpoint_validates_status_value() -> None:
    app.dependency_overrides[get_update_user_status_use_case] = FakeUpdateUserStatusUseCase
    override_auth_admin()
    client = TestClient(app)

    response = client.patch(
        "/api/v1/identity/users/11111111-1111-1111-1111-111111111111/status",
        json={"status": "UNKNOWN"},
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()

    assert response.status_code == 422
