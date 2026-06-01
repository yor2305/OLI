from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from app.modules.learning.domain.entities import Competence, CompetenceLevel


@dataclass(frozen=True)
class CreateCompetenceDTO:
    code: str
    name: str
    description: str
    domain: str
    level: CompetenceLevel


@dataclass(frozen=True)
class CompetenceDTO:
    id: UUID
    code: str
    name: str
    description: str
    domain: str
    level: CompetenceLevel
    is_active: bool
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_entity(cls, competence: Competence) -> "CompetenceDTO":
        return cls(
            id=competence.id,
            code=competence.code,
            name=competence.name,
            description=competence.description,
            domain=competence.domain,
            level=competence.level,
            is_active=competence.is_active,
            created_at=competence.created_at,
            updated_at=competence.updated_at,
        )
