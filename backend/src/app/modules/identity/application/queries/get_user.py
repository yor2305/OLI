from uuid import UUID

from app.modules.identity.application.dto.user_dto import UserDTO
from app.modules.identity.domain.repositories import UserRepository


class GetUserUseCase:
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository

    def execute(self, user_id: UUID) -> UserDTO | None:
        user = self._user_repository.find_by_id(user_id)
        if user is None:
            return None
        return UserDTO.from_entity(user)
