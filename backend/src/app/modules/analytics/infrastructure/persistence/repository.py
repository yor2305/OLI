from uuid import UUID

from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from app.modules.learning.infrastructure.persistence.models import (
    LearningPathModel,
    LearningProgressModel,
)
from app.modules.assessment.infrastructure.persistence.models import (
    EvaluationResultModel,
    StudentAnswerModel,
)


from app.modules.analytics.domain.repositories import AnalyticsRepository


class SqlAlchemyAnalyticsRepository(AnalyticsRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def count_competences_by_user(self, user_id: UUID) -> dict[str, int]:
        stmt = (
            select(
                LearningProgressModel.status,
                func.count(LearningProgressModel.id),
            )
            .where(LearningProgressModel.user_id == user_id)
            .group_by(LearningProgressModel.status)
        )
        rows = self._session.execute(stmt).all()
        return {row[0]: row[1] for row in rows}

    def total_distinct_competences(self, user_id: UUID) -> int:
        stmt = (
            select(func.count(func.distinct(LearningProgressModel.competence_id)))
            .where(LearningProgressModel.user_id == user_id)
        )
        result = self._session.execute(stmt).scalar()
        return result or 0

    def count_routes_by_user(self, user_id: UUID) -> int:
        stmt = (
            select(func.count(LearningPathModel.id))
            .where(LearningPathModel.user_id == user_id)
        )
        result = self._session.execute(stmt).scalar()
        return result or 0

    def count_exercises_submitted_by_user(self, user_id: UUID) -> int:
        stmt = (
            select(func.count(StudentAnswerModel.id))
            .where(StudentAnswerModel.user_id == user_id)
        )
        result = self._session.execute(stmt).scalar()
        return result or 0

    def count_evaluations_by_user(self, user_id: UUID) -> int:
        stmt = (
            select(func.count(EvaluationResultModel.id))
            .join(
                StudentAnswerModel,
                EvaluationResultModel.answer_id == StudentAnswerModel.id,
            )
            .where(StudentAnswerModel.user_id == user_id)
        )
        result = self._session.execute(stmt).scalar()
        return result or 0

    def average_score_by_user(self, user_id: UUID) -> float | None:
        stmt = (
            select(func.avg(EvaluationResultModel.score))
            .join(
                StudentAnswerModel,
                EvaluationResultModel.answer_id == StudentAnswerModel.id,
            )
            .where(StudentAnswerModel.user_id == user_id)
        )
        result = self._session.execute(stmt).scalar()
        return round(float(result), 1) if result is not None else None
