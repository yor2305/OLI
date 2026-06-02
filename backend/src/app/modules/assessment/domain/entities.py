from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from uuid import UUID, uuid4

from app.modules.assessment.domain.errors import InvalidEvaluationScoreError


class ExerciseType(StrEnum):
    CONCEPTUAL = "CONCEPTUAL"
    PRACTICAL = "PRACTICAL"
    CODE = "CODE"
    CASE_STUDY = "CASE_STUDY"


class ExerciseDifficulty(StrEnum):
    BASIC = "BASIC"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"


class ExerciseStatus(StrEnum):
    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"


class AnswerStatus(StrEnum):
    SUBMITTED = "SUBMITTED"
    EVALUATED = "EVALUATED"


class EvaluationLevel(StrEnum):
    NEEDS_REINFORCEMENT = "NEEDS_REINFORCEMENT"
    IN_PROGRESS = "IN_PROGRESS"
    MASTERED = "MASTERED"


@dataclass(frozen=True)
class Exercise:
    id: UUID = field(default_factory=uuid4)
    competence_id: UUID = field(default_factory=uuid4)
    title: str = ""
    instructions: str = ""
    exercise_type: ExerciseType = ExerciseType.CONCEPTUAL
    difficulty: ExerciseDifficulty = ExerciseDifficulty.BASIC
    status: ExerciseStatus = ExerciseStatus.ACTIVE
    created_at: datetime | None = None
    updated_at: datetime | None = None


@dataclass(frozen=True)
class StudentAnswer:
    id: UUID = field(default_factory=uuid4)
    exercise_id: UUID = field(default_factory=uuid4)
    user_id: UUID = field(default_factory=uuid4)
    answer_text: str = ""
    status: AnswerStatus = AnswerStatus.SUBMITTED
    submitted_at: datetime | None = None
    updated_at: datetime | None = None

    def mark_evaluated(self) -> "StudentAnswer":
        return StudentAnswer(
            id=self.id,
            exercise_id=self.exercise_id,
            user_id=self.user_id,
            answer_text=self.answer_text,
            status=AnswerStatus.EVALUATED,
            submitted_at=self.submitted_at,
            updated_at=self.updated_at,
        )


@dataclass(frozen=True)
class EvaluationResult:
    id: UUID = field(default_factory=uuid4)
    answer_id: UUID = field(default_factory=uuid4)
    score: int = 0
    level: EvaluationLevel = EvaluationLevel.NEEDS_REINFORCEMENT
    feedback_summary: str = ""
    evaluated_at: datetime | None = None

    def __post_init__(self) -> None:
        if self.score < 0 or self.score > 100:
            raise InvalidEvaluationScoreError("El puntaje debe estar entre 0 y 100")
