from dataclasses import dataclass
from uuid import UUID

from app.modules.learning.domain.entities import (
    LearningRecommendationAction,
    LearningRecommendationPriority,
)


@dataclass(frozen=True)
class LearningNextStepRecommendationDTO:
    user_id: UUID
    action: LearningRecommendationAction
    priority: LearningRecommendationPriority
    title: str
    description: str
    reason: str
    competence_id: UUID | None = None
    competence_name: str | None = None
    competence_description: str | None = None
    progress_id: UUID | None = None
    path_id: UUID | None = None
