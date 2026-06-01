from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from uuid import UUID, uuid4


class UserStatus(StrEnum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True)
class Role:
    id: UUID
    code: str
    name: str
    description: str | None
    created_at: datetime


@dataclass(frozen=True)
class User:
    id: UUID = field(default_factory=uuid4)
    full_name: str = ""
    email: str = ""
    password_hash: str = ""
    status: UserStatus = UserStatus.ACTIVE
    role_id: UUID = field(default_factory=uuid4)
    created_at: datetime | None = None
    updated_at: datetime | None = None


@dataclass(frozen=True)
class Session:
    id: UUID = field(default_factory=uuid4)
    user_id: UUID = field(default_factory=uuid4)
    started_at: datetime | None = None
    ended_at: datetime | None = None
    is_active: bool = True
