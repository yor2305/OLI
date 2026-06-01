from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.modules.learning.domain.entities import CompetenceLevel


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
