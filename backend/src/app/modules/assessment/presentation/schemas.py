from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.modules.assessment.domain.entities import EvaluationLevel, ExerciseDifficulty, ExerciseType


class CreateExerciseRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    competence_id: UUID
    title: str = Field(min_length=3, max_length=150)
    instructions: str = Field(min_length=10, max_length=2000)
    exercise_type: ExerciseType
    difficulty: ExerciseDifficulty


class ExerciseResponse(BaseModel):
    id: UUID
    competence_id: UUID
    title: str
    instructions: str
    exercise_type: str
    difficulty: str
    status: str
    created_at: datetime
    updated_at: datetime


class ListExercisesQuery(BaseModel):
    model_config = ConfigDict(extra="forbid")

    offset: int = Field(default=0, ge=0)
    limit: int = Field(default=50, ge=1, le=100)
    competence_id: UUID | None = None
    active_only: bool = True


class SubmitStudentAnswerRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    exercise_id: UUID
    user_id: UUID
    answer_text: str = Field(min_length=1, max_length=5000)


class StudentAnswerResponse(BaseModel):
    id: UUID
    exercise_id: UUID
    user_id: UUID
    answer_text: str
    status: str
    submitted_at: datetime
    updated_at: datetime


class EvaluateStudentAnswerRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    answer_id: UUID
    score: int = Field(ge=0, le=100)
    level: EvaluationLevel
    feedback_summary: str = Field(min_length=10, max_length=500)


class EvaluationResultResponse(BaseModel):
    id: UUID
    answer_id: UUID
    score: int
    level: str
    feedback_summary: str
    evaluated_at: datetime
