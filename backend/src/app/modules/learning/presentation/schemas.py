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


class LearningProgressResponse(BaseModel):
    id: UUID
    user_id: UUID
    path_id: UUID
    competence_id: UUID
    status: str
    evidence_count: int
    created_at: datetime
    updated_at: datetime


class UpdateLearningProgressRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    status: LearningProgressStatus
    evidence_type: str = Field(min_length=3, max_length=40, pattern=r"^[A-Za-z0-9_-]+$")
    evidence_summary: str = Field(min_length=10, max_length=500)
