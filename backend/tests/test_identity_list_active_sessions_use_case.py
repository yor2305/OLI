from datetime import datetime, timezone
from uuid import UUID

from app.modules.identity.application.queries.list_active_sessions_by_user import (
    ListActiveSessionsByUserUseCase,
)
from app.modules.identity.domain.entities import Session


class InMemorySessionRepository:
    def __init__(self, sessions: list[Session]) -> None:
        self._sessions = sessions

    def create(self, session: Session) -> Session:
        return session

    def find_by_id(self, session_id: UUID) -> Session | None:
        return next((s for s in self._sessions if s.id == session_id), None)

    def find_active_by_user_id(self, user_id: UUID) -> list[Session]:
        return [s for s in self._sessions if s.user_id == user_id and s.is_active]

    def end_session(self, session_id: UUID) -> Session | None:
        return self.find_by_id(session_id)


def test_list_active_sessions_by_user_returns_only_active_sessions() -> None:
    user_id = UUID("11111111-1111-1111-1111-111111111111")
    sessions = [
        Session(
            id=UUID("aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa"),
            user_id=user_id,
            started_at=datetime(2026, 6, 1, tzinfo=timezone.utc),
            ended_at=None,
            is_active=True,
        ),
        Session(
            id=UUID("bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb"),
            user_id=user_id,
            started_at=datetime(2026, 6, 1, tzinfo=timezone.utc),
            ended_at=datetime(2026, 6, 1, 0, 10, tzinfo=timezone.utc),
            is_active=False,
        ),
    ]
    repository = InMemorySessionRepository(sessions)
    use_case = ListActiveSessionsByUserUseCase(repository)

    result = use_case.execute(user_id)

    assert len(result) == 1
    assert result[0].id == UUID("aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa")
