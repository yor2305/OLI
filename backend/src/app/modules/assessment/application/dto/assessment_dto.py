from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from app.modules.assessment.domain.entities import (
    AnswerStatus,
    EvaluationLevel,
    EvaluationResult,
    Exercise,
    ExerciseDifficulty,
    ExerciseStatus,
    ExerciseType,
    StudentAnswer,
)


@dataclass(frozen=True)
class CreateExerciseDTO:
    competence_id: UUID
    title: str
    instructions: str
    exercise_type: ExerciseType
    difficulty: ExerciseDifficulty


@dataclass(frozen=True)
class SubmitStudentAnswerDTO:
    exercise_id: UUID
    user_id: UUID
    answer_text: str


@dataclass(frozen=True)
class EvaluateStudentAnswerDTO:
    answer_id: UUID
    score: int
    level: EvaluationLevel
    feedback_summary: str


@dataclass(frozen=True)
class ExerciseDTO:
    id: UUID
    competence_id: UUID
    title: str
    instructions: str
    exercise_type: ExerciseType
    difficulty: ExerciseDifficulty
    status: ExerciseStatus
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_entity(cls, exercise: Exercise) -> "ExerciseDTO":
        return cls(
            id=exercise.id,
            competence_id=exercise.competence_id,
            title=exercise.title,
            instructions=exercise.instructions,
            exercise_type=exercise.exercise_type,
            difficulty=exercise.difficulty,
            status=exercise.status,
            created_at=exercise.created_at,
            updated_at=exercise.updated_at,
        )


@dataclass(frozen=True)
class StudentAnswerDTO:
    id: UUID
    exercise_id: UUID
    user_id: UUID
    answer_text: str
    status: AnswerStatus
    submitted_at: datetime
    updated_at: datetime

    @classmethod
    def from_entity(cls, answer: StudentAnswer) -> "StudentAnswerDTO":
        return cls(
            id=answer.id,
            exercise_id=answer.exercise_id,
            user_id=answer.user_id,
            answer_text=answer.answer_text,
            status=answer.status,
            submitted_at=answer.submitted_at,
            updated_at=answer.updated_at,
        )


@dataclass(frozen=True)
class EvaluationResultDTO:
    id: UUID
    answer_id: UUID
    score: int
    level: EvaluationLevel
    feedback_summary: str
    evaluated_at: datetime

    @classmethod
    def from_entity(cls, result: EvaluationResult) -> "EvaluationResultDTO":
        return cls(
            id=result.id,
            answer_id=result.answer_id,
            score=result.score,
            level=result.level,
            feedback_summary=result.feedback_summary,
            evaluated_at=result.evaluated_at,
        )
