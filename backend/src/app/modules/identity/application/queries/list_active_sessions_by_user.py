from collections.abc import Sequence
from uuid import UUID

from app.modules.identity.application.dto.session_dto import SessionDTO
from app.modules.identity.domain.repositories import SessionRepository


class ListActiveSessionsByUserUseCase:
    def __init__(self, session_repository: SessionRepository) -> None:
        self._session_repository = session_repository

    def execute(self, user_id: UUID) -> Sequence[SessionDTO]:
        sessions = self._session_repository.find_active_by_user_id(user_id)
        return [SessionDTO.from_entity(s) for s in sessions]
