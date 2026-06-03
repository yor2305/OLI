from uuid import UUID

from app.modules.analytics.application.dto.user_learning_summary_dto import (
    UserLearningSummaryDTO,
)
from app.modules.analytics.domain.repositories import AnalyticsRepository


class GetUserLearningSummaryUseCase:
    def __init__(self, repository: AnalyticsRepository) -> None:
        self._repository = repository

    def execute(self, user_id: UUID) -> UserLearningSummaryDTO:
        total_competences = self._repository.total_distinct_competences(user_id)
        competences_by_status = self._repository.count_competences_by_user(user_id)
        total_routes = self._repository.count_routes_by_user(user_id)
        total_exercises_submitted = self._repository.count_exercises_submitted_by_user(user_id)
        total_evaluations = self._repository.count_evaluations_by_user(user_id)
        average_score = self._repository.average_score_by_user(user_id)

        return UserLearningSummaryDTO(
            total_competences=total_competences,
            competences_by_status=competences_by_status,
            total_routes=total_routes,
            total_exercises_submitted=total_exercises_submitted,
            total_evaluations=total_evaluations,
            average_score=average_score,
        )
