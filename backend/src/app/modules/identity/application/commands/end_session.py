from uuid import UUID

from app.modules.identity.application.dto.session_dto import SessionDTO
from app.modules.identity.application.errors import SessionNotFoundError
from app.modules.identity.domain.repositories import SessionRepository


class EndSessionUseCase:
    def __init__(self, session_repository: SessionRepository) -> None:
        self._session_repository = session_repository

    def execute(self, session_id: UUID) -> SessionDTO:
        ended = self._session_repository.end_session(session_id)
        if ended is None:
            raise SessionNotFoundError("Sesión no encontrada")
        return SessionDTO.from_entity(ended)
