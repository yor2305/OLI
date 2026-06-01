from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass(frozen=True)
class Role:
    id: UUID
    code: str
    name: str
    description: str | None
    created_at: datetime
