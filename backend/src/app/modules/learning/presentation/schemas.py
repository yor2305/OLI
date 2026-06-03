from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.modules.learning.domain.entities import CompetenceLevel, LearningProgressStatus


class CreateCompetenceRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    code: str = Field(min_length=3, max_length=50, pattern=r"^[A-Za-z0-9_-]+$")
    name: str = Field(min_length=3, max_length=150)
    description: str = Field(min_length=10, max_length=500)
    domain: str = Field(min_length=3, max_length=80)
    level: CompetenceLevel


class CompetenceResponse(BaseModel):
    id: UUID
    code: str
    name: str
    description: str
    domain: str
    level: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class ListCompetencesQuery(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    offset: int = Field(default=0, ge=0)
    limit: int = Field(default=50, ge=1, le=100)
    domain: str | None = Field(default=None, min_length=3, max_length=80)
    active_only: bool = True


class CreateLearningPathRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    user_id: UUID
    title: str = Field(min_length=3, max_length=150)
    objective: str = Field(min_length=10, max_length=500)
    competence_ids: list[UUID] = Field(min_length=1, max_length=20)


class LearningPathResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    objective: str
    status: str
    created_at: datetime
    updated_at: datetime


class LearningPathCompetenceProgressResponse(BaseModel):
    sequence_order: int
    competence_id: UUID
    competence_code: str
    competence_name: str
    competence_description: str
    competence_domain: str
    competence_level: str
    progress_id: UUID | None
    progress_status: str | None
    evidence_count: int


class LearningPathDetailsResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    objective: str
    status: str
    created_at: datetime
    updated_at: datetime
    competences: list[LearningPathCompetenceProgressResponse]


class LearningProgressResponse(BaseModel):
    id: UUID
    user_id: UUID
    path_id: UUID
    competence_id: UUID
    status: str
    evidence_count: int
    created_at: datetime
    updated_at: datetime


class LearningDiagnosticSummaryResponse(BaseModel):
    user_id: UUID
    level: str
    summary: str
    recommended_action: str
    total_paths: int
    total_progress_items: int
    mastered_count: int
    in_progress_count: int
    reinforcement_count: int
    not_started_count: int
    evidence_count: int


class LearningNextStepRecommendationResponse(BaseModel):
    user_id: UUID
    action: str
    priority: str
    title: str
    description: str
    reason: str
    competence_id: UUID | None = None
    competence_name: str | None = None
    competence_description: str | None = None
    progress_id: UUID | None = None
    path_id: UUID | None = None


class UpdateLearningProgressRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    status: LearningProgressStatus
    evidence_type: str = Field(min_length=3, max_length=40, pattern=r"^[A-Za-z0-9_-]+$")
    evidence_summary: str = Field(min_length=10, max_length=500)
