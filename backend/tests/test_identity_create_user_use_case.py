from datetime import datetime, timezone
from uuid import UUID

import pytest

from app.modules.identity.application.commands.create_user import CreateUserUseCase
from app.modules.identity.application.dto.user_dto import CreateUserDTO
from app.modules.identity.application.errors import (
    DuplicateEmailError,
    RoleNotFoundError,
    UserRegistrationRoleError,
)
from app.modules.identity.domain.entities import Role
from app.modules.identity.domain.entities import User, UserStatus


class InMemoryUserRepository:
    def __init__(self) -> None:
        self._users: list[User] = []

    def create(self, user: User) -> User:
        now = datetime.now(timezone.utc)
        created = User(
            id=user.id,
            full_name=user.full_name,
            email=user.email,
            password_hash=user.password_hash,
            status=user.status,
            role_id=user.role_id,
            created_at=now,
            updated_at=now,
        )
        self._users.append(created)
        return created

    def find_by_id(self, user_id: UUID) -> User | None:
        return next((u for u in self._users if u.id == user_id), None)

    def find_by_email(self, email: str) -> User | None:
        return next((u for u in self._users if u.email == email), None)

    def list_all(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        status: UserStatus | None = None,
    ) -> list[User]:
        users = self._users
        if status is not None:
            users = [u for u in users if u.status == status]
        return users[offset : offset + limit]

    def update(self, user: User) -> User:
        return user


class InMemoryRoleRepository:
    def __init__(self, roles: list[Role]) -> None:
        self._roles = roles

    def list_roles(self) -> list[Role]:
        return self._roles

    def find_by_id(self, role_id: UUID) -> Role | None:
        return next((role for role in self._roles if role.id == role_id), None)


def build_role() -> Role:
    return Role(
        id=UUID("00000000-0000-0000-0000-000000000001"),
        code="STUDENT",
        name="Estudiante",
        description="Rol base para estudiantes",
        created_at=datetime.now(timezone.utc),
    )


def build_admin_role() -> Role:
    return Role(
        id=UUID("00000000-0000-0000-0000-000000000003"),
        code="ADMIN",
        name="Administrador",
        description="Rol administrador",
        created_at=datetime.now(timezone.utc),
    )


def test_create_user_hashes_password_and_returns_user_dto() -> None:
    repository = InMemoryUserRepository()
    role_repository = InMemoryRoleRepository([build_role()])
    use_case = CreateUserUseCase(repository, role_repository)

    dto = CreateUserDTO(
        full_name="Ada Lovelace",
        email="Ada@Example.com",
        password="s3cret",
        role_id=UUID("00000000-0000-0000-0000-000000000001"),
    )

    result = use_case.execute(dto)

    assert result.email == "ada@example.com"
    stored_user = repository.find_by_email("ada@example.com")
    assert stored_user is not None
    assert stored_user.password_hash != "s3cret"
    assert stored_user.password_hash


def test_create_user_rejects_duplicate_email() -> None:
    repository = InMemoryUserRepository()
    role_repository = InMemoryRoleRepository([build_role()])
    use_case = CreateUserUseCase(repository, role_repository)

    dto = CreateUserDTO(
        full_name="Ada Lovelace",
        email="ada@example.com",
        password="s3cret",
        role_id=UUID("00000000-0000-0000-0000-000000000001"),
    )
    use_case.execute(dto)

    with pytest.raises(DuplicateEmailError, match="ya está registrado"):
        use_case.execute(dto)


def test_create_user_rejects_unknown_role() -> None:
    repository = InMemoryUserRepository()
    role_repository = InMemoryRoleRepository([])
    use_case = CreateUserUseCase(repository, role_repository)

    dto = CreateUserDTO(
        full_name="Ada Lovelace",
        email="ada@example.com",
        password="s3cret",
        role_id=UUID("00000000-0000-0000-0000-000000000001"),
    )

    with pytest.raises(RoleNotFoundError, match="Rol no encontrado"):
        use_case.execute(dto)


def test_self_registration_rejects_privileged_role() -> None:
    repository = InMemoryUserRepository()
    role_repository = InMemoryRoleRepository([build_admin_role()])
    use_case = CreateUserUseCase(repository, role_repository)

    dto = CreateUserDTO(
        full_name="Mallory",
        email="mallory@example.com",
        password="s3cret12",
        role_id=UUID("00000000-0000-0000-0000-000000000003"),
    )

    with pytest.raises(UserRegistrationRoleError, match="estudiante"):
        use_case.execute(dto, allow_privileged_roles=False)


def test_privileged_creation_allows_admin_role() -> None:
    repository = InMemoryUserRepository()
    role_repository = InMemoryRoleRepository([build_admin_role()])
    use_case = CreateUserUseCase(repository, role_repository)

    dto = CreateUserDTO(
        full_name="Admin",
        email="admin@example.com",
        password="s3cret12",
        role_id=UUID("00000000-0000-0000-0000-000000000003"),
    )

    result = use_case.execute(dto, allow_privileged_roles=True)
    assert result.email == "admin@example.com"
