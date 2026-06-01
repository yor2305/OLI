from datetime import datetime, timezone
from uuid import UUID

import pytest

from app.modules.identity.application.commands.create_user import CreateUserUseCase
from app.modules.identity.application.dto.user_dto import CreateUserDTO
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


def test_create_user_hashes_password_and_returns_user_dto() -> None:
    repository = InMemoryUserRepository()
    use_case = CreateUserUseCase(repository)

    dto = CreateUserDTO(
        full_name="Ada Lovelace",
        email="ada@example.com",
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
    use_case = CreateUserUseCase(repository)

    dto = CreateUserDTO(
        full_name="Ada Lovelace",
        email="ada@example.com",
        password="s3cret",
        role_id=UUID("00000000-0000-0000-0000-000000000001"),
    )
    use_case.execute(dto)

    with pytest.raises(ValueError, match="ya está registrado"):
        use_case.execute(dto)
