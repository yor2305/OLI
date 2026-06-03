from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from uuid import UUID, uuid4

from app.modules.learning.domain.errors import InvalidLearningProgressTransitionError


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


class LearningDiagnosticLevel(StrEnum):
    NO_ROUTE = "NO_ROUTE"
    READY_TO_START = "READY_TO_START"
    ACTIVE = "ACTIVE"
    NEEDS_REINFORCEMENT = "NEEDS_REINFORCEMENT"
    MASTERING = "MASTERING"


class LearningRecommendationAction(StrEnum):
    CREATE_ROUTE = "CREATE_ROUTE"
    START_PRACTICE = "START_PRACTICE"
    CONTINUE_PRACTICE = "CONTINUE_PRACTICE"
    REINFORCE = "REINFORCE"
    ADVANCED_ASSESSMENT = "ADVANCED_ASSESSMENT"


class LearningRecommendationPriority(StrEnum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


ALLOWED_PROGRESS_TRANSITIONS: dict[LearningProgressStatus, set[LearningProgressStatus]] = {
    LearningProgressStatus.NOT_STARTED: {LearningProgressStatus.IN_PROGRESS},
    LearningProgressStatus.IN_PROGRESS: {
        LearningProgressStatus.IN_REINFORCEMENT,
        LearningProgressStatus.MASTERED,
    },
    LearningProgressStatus.IN_REINFORCEMENT: {
        LearningProgressStatus.IN_PROGRESS,
        LearningProgressStatus.MASTERED,
    },
    LearningProgressStatus.MASTERED: {LearningProgressStatus.IN_REINFORCEMENT},
}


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

    def transition_to(self, new_status: LearningProgressStatus) -> "LearningProgress":
        if new_status == self.status:
            return LearningProgress(
                id=self.id,
                user_id=self.user_id,
                path_id=self.path_id,
                competence_id=self.competence_id,
                status=self.status,
                evidence_count=self.evidence_count + 1,
                created_at=self.created_at,
                updated_at=self.updated_at,
            )

        allowed_statuses = ALLOWED_PROGRESS_TRANSITIONS[self.status]
        if new_status not in allowed_statuses:
            raise InvalidLearningProgressTransitionError(
                f"Transicion de progreso no permitida: {self.status.value} -> {new_status.value}"
            )

        return LearningProgress(
            id=self.id,
            user_id=self.user_id,
            path_id=self.path_id,
            competence_id=self.competence_id,
            status=new_status,
            evidence_count=self.evidence_count + 1,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )


@dataclass(frozen=True)
class LearningProgressEvidence:
    id: UUID = field(default_factory=uuid4)
    progress_id: UUID = field(default_factory=uuid4)
    previous_status: LearningProgressStatus = LearningProgressStatus.NOT_STARTED
    new_status: LearningProgressStatus = LearningProgressStatus.IN_PROGRESS
    evidence_type: str = "MANUAL"
    evidence_summary: str = ""
    created_at: datetime | None = None
