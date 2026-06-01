from collections.abc import Sequence

from app.modules.identity.application.dto.role_dto import RoleDTO
from app.modules.identity.domain.repositories import RoleRepository


class ListRolesUseCase:
    def __init__(self, repository: RoleRepository) -> None:
        self._repository = repository

    def execute(self) -> Sequence[RoleDTO]:
        return [RoleDTO.from_entity(role) for role in self._repository.list_roles()]
