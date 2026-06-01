from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from app.modules.identity.domain.entities import User, UserStatus


class CreateUserDTO:
    def __init__(self, full_name: str, email: str, password: str, role_id: UUID) -> None:
        self.full_name = full_name
        self.email = email
        self.password = password
        self.role_id = role_id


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
