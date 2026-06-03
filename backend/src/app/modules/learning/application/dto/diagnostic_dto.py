from dataclasses import dataclass
from uuid import UUID

from app.modules.learning.domain.entities import LearningDiagnosticLevel


@dataclass(frozen=True)
class LearningDiagnosticSummaryDTO:
    user_id: UUID
    level: LearningDiagnosticLevel
    summary: str
    recommended_action: str
    total_paths: int
    total_progress_items: int
    mastered_count: int
    in_progress_count: int
    reinforcement_count: int
    not_started_count: int
    evidence_count: int
