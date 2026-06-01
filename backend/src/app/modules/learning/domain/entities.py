from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from uuid import UUID, uuid4


class CompetenceLevel(StrEnum):
    BASIC = "BASIC"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"


@dataclass(frozen=True)
class Competence:
    id: UUID = field(default_factory=uuid4)
    code: str = ""
    name: str = ""
    description: str = ""
    domain: str = ""
    level: CompetenceLevel = CompetenceLevel.BASIC
    is_active: bool = True
    created_at: datetime | None = None
    updated_at: datetime | None = None
