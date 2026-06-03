from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from app.modules.identity.domain.entities import User, UserStatus


@dataclass(frozen=True)
class CreateUserDTO:
    full_name: str
    email: str
    password: str
    role_id: UUID


@dataclass(frozen=True)
class UserDTO:
    id: UUID
    full_name: str
    email: str
    status: UserStatus
    role_id: UUID
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_entity(cls, user: User) -> "UserDTO":
        return cls(
            id=user.id,
            full_name=user.full_name,
            email=user.email,
            status=user.status,
            role_id=user.role_id,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )
