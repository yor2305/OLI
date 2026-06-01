from datetime import datetime, timezone
from uuid import UUID

import pytest

from app.modules.identity.application.commands.update_user_status import UpdateUserStatusUseCase
from app.modules.identity.domain.entities import User, UserStatus


class InMemoryUserRepository:
    def __init__(self, users: list[User]) -> None:
        self._users = users

    def create(self, user: User) -> User:
        self._users.append(user)
        return user

    def find_by_id(self, user_id: UUID) -> User | None:
        return next((u for u in self._users if u.id == user_id), None)

    def find_by_email(self, email: str) -> User | None:
        return next((u for u in self._users if u.email == email), None)

    def list_all(self, *, offset: int = 0, limit: int = 50, status: UserStatus | None = None):
        users = self._users
        if status is not None:
            users = [u for u in users if u.status == status]
        return users[offset : offset + limit]

    def update(self, user: User) -> User:
        for idx, existing in enumerate(self._users):
            if existing.id == user.id:
                updated = User(
                    id=user.id,
                    full_name=user.full_name,
                    email=user.email,
                    password_hash=user.password_hash,
                    status=user.status,
                    role_id=user.role_id,
                    created_at=existing.created_at,
                    updated_at=datetime.now(timezone.utc),
                )
                self._users[idx] = updated
                return updated
        raise ValueError("Usuario no encontrado")


def test_update_user_status_changes_status() -> None:
    user = User(
        id=UUID("11111111-1111-1111-1111-111111111111"),
        full_name="Ada Lovelace",
        email="ada@example.com",
        password_hash="hash",
        status=UserStatus.ACTIVE,
        role_id=UUID("00000000-0000-0000-0000-000000000001"),
        created_at=datetime(2026, 6, 1, tzinfo=timezone.utc),
        updated_at=datetime(2026, 6, 1, tzinfo=timezone.utc),
    )
    repo = InMemoryUserRepository([user])
    use_case = UpdateUserStatusUseCase(repo)

    result = use_case.execute(user_id=user.id, status=UserStatus.BLOCKED)

    assert result.status == UserStatus.BLOCKED


def test_update_user_status_raises_when_not_found() -> None:
    repo = InMemoryUserRepository([])
    use_case = UpdateUserStatusUseCase(repo)

    with pytest.raises(ValueError, match="Usuario no encontrado"):
        use_case.execute(
            user_id=UUID("11111111-1111-1111-1111-111111111111"),
            status=UserStatus.BLOCKED,
        )
