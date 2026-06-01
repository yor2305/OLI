from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from app.modules.identity.domain.entities import Session


@dataclass(frozen=True)
class SessionDTO:
    id: UUID
    user_id: UUID
    started_at: datetime
    ended_at: datetime | None
    is_active: bool

    @classmethod
    def from_entity(cls, session: Session) -> "SessionDTO":
        return cls(
            id=session.id,
            user_id=session.user_id,
            started_at=session.started_at,
            ended_at=session.ended_at,
            is_active=session.is_active,
        )
