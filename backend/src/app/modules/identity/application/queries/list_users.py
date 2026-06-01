from collections.abc import Sequence

from app.modules.identity.application.dto.user_dto import UserDTO
from app.modules.identity.domain.entities import UserStatus
from app.modules.identity.domain.repositories import UserRepository


class ListUsersUseCase:
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository

    def execute(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        status: UserStatus | None = None,
    ) -> Sequence[UserDTO]:
        users = self._user_repository.list_all(offset=offset, limit=limit, status=status)
        return [UserDTO.from_entity(u) for u in users]
