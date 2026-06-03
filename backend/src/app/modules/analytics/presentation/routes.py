from uuid import UUID

from fastapi import APIRouter, Depends

from app.modules.analytics.application.dto.user_learning_summary_dto import (
    UserLearningSummaryDTO,
)
from app.modules.analytics.application.queries.get_user_learning_summary import (
    GetUserLearningSummaryUseCase,
)
from app.modules.analytics.domain.repositories import AnalyticsRepository
from app.modules.analytics.infrastructure.persistence.repository import (
    SqlAlchemyAnalyticsRepository,
)
from app.modules.analytics.presentation.schemas import UserLearningSummaryResponse
from sqlalchemy.orm import Session

from app.shared.authorization import AuthenticatedUser, ensure_owner_or_role, require_role
from app.shared.db.session import get_db_session

router = APIRouter(prefix="/analytics", tags=["analytics"])


def get_analytics_repository(
    session: Session = Depends(get_db_session),
) -> AnalyticsRepository:
    return SqlAlchemyAnalyticsRepository(session)


def get_user_learning_summary_use_case(
    repository=Depends(get_analytics_repository),
) -> GetUserLearningSummaryUseCase:
    return GetUserLearningSummaryUseCase(repository)


@router.get(
    "/users/{user_id}/learning-summary",
    response_model=UserLearningSummaryResponse,
)
def get_user_learning_summary(
    user_id: UUID,
    current_user: AuthenticatedUser = Depends(require_role("STUDENT", "TEACHER", "ADMIN")),
    use_case=Depends(get_user_learning_summary_use_case),
) -> UserLearningSummaryDTO:
    ensure_owner_or_role(current_user, user_id, detail="Students can only view their own summary")

    return use_case.execute(user_id)
