from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from app.modules.learning.domain.entities import (
    LearningPath,
    LearningPathStatus,
    LearningProgress,
    LearningProgressStatus,
)


@dataclass(frozen=True)
class CreateLearningPathDTO:
    user_id: UUID
    title: str
    objective: str
    competence_ids: list[UUID]


@dataclass(frozen=True)
class UpdateLearningProgressDTO:
    progress_id: UUID
    status: LearningProgressStatus
    evidence_type: str
    evidence_summary: str


@dataclass(frozen=True)
class LearningPathDTO:
    id: UUID
    user_id: UUID
    title: str
    objective: str
    status: LearningPathStatus
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_entity(cls, path: LearningPath) -> "LearningPathDTO":
        return cls(
            id=path.id,
            user_id=path.user_id,
            title=path.title,
            objective=path.objective,
            status=path.status,
            created_at=path.created_at,
            updated_at=path.updated_at,
        )


@dataclass(frozen=True)
class LearningProgressDTO:
    id: UUID
    user_id: UUID
    path_id: UUID
    competence_id: UUID
    status: LearningProgressStatus
    evidence_count: int
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_entity(cls, progress: LearningProgress) -> "LearningProgressDTO":
        return cls(
            id=progress.id,
            user_id=progress.user_id,
            path_id=progress.path_id,
            competence_id=progress.competence_id,
            status=progress.status,
            evidence_count=progress.evidence_count,
            created_at=progress.created_at,
            updated_at=progress.updated_at,
        )


@dataclass(frozen=True)
class LearningPathCompetenceProgressDTO:
    sequence_order: int
    competence_id: UUID
    competence_code: str
    competence_name: str
    competence_description: str
    competence_domain: str
    competence_level: str
    progress_id: UUID | None
    progress_status: LearningProgressStatus | None
    evidence_count: int


@dataclass(frozen=True)
class LearningPathDetailsDTO:
    id: UUID
    user_id: UUID
    title: str
    objective: str
    status: LearningPathStatus
    created_at: datetime
    updated_at: datetime
    competences: list[LearningPathCompetenceProgressDTO]
