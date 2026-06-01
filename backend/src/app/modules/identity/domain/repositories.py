from collections.abc import Sequence
from typing import Protocol

from app.modules.identity.domain.entities import Role


class RoleRepository(Protocol):
    def list_roles(self) -> Sequence[Role]:
        ...
