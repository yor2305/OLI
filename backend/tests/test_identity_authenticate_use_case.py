from datetime import datetime, timezone
from uuid import UUID

import pytest

from app.modules.identity.application.commands.authenticate_user import AuthenticateUserUseCase
from app.modules.identity.application.errors import InactiveUserError, InvalidCredentialsError
from app.modules.identity.domain.entities import Session, User, UserStatus
from app.shared.security import pwd_context


class InMemoryUserRepository:
    def __init__(self, users: list[User]) -> None:
        self._users = users

    def create(self, user: User) -> User:
        self._users.append(user)
        return user

    def find_by_id(self, user_id):
        return next((u for u in self._users if u.id == user_id), None)

    def find_by_email(self, email: str):
        return next((u for u in self._users if u.email == email), None)

    def list_all(self, *, offset: int = 0, limit: int = 50, status=None):
        users = self._users
        if status is not None:
            users = [u for u in users if u.status == status]
        return users[offset : offset + limit]

    def update(self, user: User) -> User:
        return user


class InMemorySessionRepository:
    def __init__(self) -> None:
        self.created_sessions: list[Session] = []

    def create(self, session: Session) -> Session:
        created = Session(
            id=session.id,
            user_id=session.user_id,
            started_at=datetime.now(timezone.utc),
            ended_at=None,
            is_active=True,
        )
        self.created_sessions.append(created)
        return created

    def find_by_id(self, session_id):
        return next((s for s in self.created_sessions if s.id == session_id), None)

    def find_active_by_user_id(self, user_id):
        return [s for s in self.created_sessions if s.user_id == user_id and s.is_active]

    def end_session(self, session_id):
        return self.find_by_id(session_id)


def build_user(*, status: UserStatus = UserStatus.ACTIVE) -> User:
    return User(
        id=UUID("11111111-1111-1111-1111-111111111111"),
        full_name="Ada Lovelace",
        email="ada@example.com",
        password_hash=pwd_context.hash("secret123"),
        status=status,
        role_id=UUID("00000000-0000-0000-0000-000000000001"),
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )


def test_authenticate_user_creates_active_session() -> None:
    user_repository = InMemoryUserRepository([build_user()])
    session_repository = InMemorySessionRepository()
    use_case = AuthenticateUserUseCase(user_repository, session_repository)

    result = use_case.execute(email="Ada@Example.com", password="secret123")

    assert result.user_id == UUID("11111111-1111-1111-1111-111111111111")
    assert result.is_active is True
    assert len(session_repository.created_sessions) == 1


def test_authenticate_user_rejects_invalid_password() -> None:
    user_repository = InMemoryUserRepository([build_user()])
    session_repository = InMemorySessionRepository()
    use_case = AuthenticateUserUseCase(user_repository, session_repository)

    with pytest.raises(InvalidCredentialsError, match="Credenciales inválidas"):
        use_case.execute(email="ada@example.com", password="wrong-pass")


def test_authenticate_user_rejects_inactive_user() -> None:
    user_repository = InMemoryUserRepository([build_user(status=UserStatus.INACTIVE)])
    session_repository = InMemorySessionRepository()
    use_case = AuthenticateUserUseCase(user_repository, session_repository)

    with pytest.raises(InactiveUserError, match="Usuario inactivo"):
        use_case.execute(email="ada@example.com", password="secret123")
