from uuid import UUID

from app.modules.identity.application.dto.user_dto import UserDTO
from app.modules.identity.application.errors import UserNotFoundError
from app.modules.identity.domain.entities import User, UserStatus
from app.modules.identity.domain.repositories import UserRepository


class UpdateUserStatusUseCase:
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository

    def execute(self, *, user_id: UUID, status: UserStatus) -> UserDTO:
        user = self._user_repository.find_by_id(user_id)
        if user is None:
            raise UserNotFoundError("Usuario no encontrado")

        updated = self._user_repository.update(
            User(
                id=user.id,
                full_name=user.full_name,
                email=user.email,
                password_hash=user.password_hash,
                status=status,
                role_id=user.role_id,
                created_at=user.created_at,
                updated_at=user.updated_at,
            )
        )
        return UserDTO.from_entity(updated)
