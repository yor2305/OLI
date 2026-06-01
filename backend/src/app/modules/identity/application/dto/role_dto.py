from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from app.modules.identity.domain.entities import Role


@dataclass(frozen=True)
class RoleDTO:
    id: UUID
    code: str
    name: str
    description: str | None
    created_at: datetime

    @classmethod
    def from_entity(cls, role: Role) -> "RoleDTO":
        return cls(
            id=role.id,
            code=role.code,
            name=role.name,
            description=role.description,
            created_at=role.created_at,
        )
