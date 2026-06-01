from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from uuid import UUID, uuid4


class CompetenceLevel(StrEnum):
    BASIC = "BASIC"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"


class LearningPathStatus(StrEnum):
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    PAUSED = "PAUSED"


class LearningProgressStatus(StrEnum):
    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    IN_REINFORCEMENT = "IN_REINFORCEMENT"
    MASTERED = "MASTERED"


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


@dataclass(frozen=True)
class LearningPath:
    id: UUID = field(default_factory=uuid4)
    user_id: UUID = field(default_factory=uuid4)
    title: str = ""
    objective: str = ""
    status: LearningPathStatus = LearningPathStatus.ACTIVE
    created_at: datetime | None = None
    updated_at: datetime | None = None


@dataclass(frozen=True)
class LearningPathCompetence:
    path_id: UUID
    competence_id: UUID
    sequence_order: int


@dataclass(frozen=True)
class LearningProgress:
    id: UUID = field(default_factory=uuid4)
    user_id: UUID = field(default_factory=uuid4)
    path_id: UUID = field(default_factory=uuid4)
    competence_id: UUID = field(default_factory=uuid4)
    status: LearningProgressStatus = LearningProgressStatus.NOT_STARTED
    evidence_count: int = 0
    created_at: datetime | None = None
    updated_at: datetime | None = None
