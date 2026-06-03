from fastapi.testclient import TestClient

from app.main import app
from app.modules.analytics.application.dto.user_learning_summary_dto import (
    UserLearningSummaryDTO,
)
from app.modules.analytics.application.queries.get_user_learning_summary import (
    GetUserLearningSummaryUseCase,
)
from app.modules.analytics.infrastructure.persistence.repository import (
    SqlAlchemyAnalyticsRepository,
)
from app.modules.analytics.presentation.routes import (
    get_analytics_repository,
    get_user_learning_summary_use_case,
)
from tests.helpers import override_auth_student, override_auth_teacher, VALID_SESSION_HEADER, STUDENT_USER_ID

_SUMMARY_DTO = UserLearningSummaryDTO(
    total_competences=5,
    competences_by_status={
        "NOT_STARTED": 2,
        "IN_PROGRESS": 1,
        "MASTERED": 1,
        "IN_REINFORCEMENT": 1,
    },
    total_routes=2,
    total_exercises_submitted=10,
    total_evaluations=5,
    average_score=72.5,
)


class FakeAnalyticsRepository:
    def total_distinct_competences(self, user_id):  # noqa: ARG002
        return _SUMMARY_DTO.total_competences

    def count_competences_by_user(self, user_id):  # noqa: ARG002
        return dict(_SUMMARY_DTO.competences_by_status)

    def count_routes_by_user(self, user_id):  # noqa: ARG002
        return _SUMMARY_DTO.total_routes

    def count_exercises_submitted_by_user(self, user_id):  # noqa: ARG002
        return _SUMMARY_DTO.total_exercises_submitted

    def count_evaluations_by_user(self, user_id):  # noqa: ARG002
        return _SUMMARY_DTO.total_evaluations

    def average_score_by_user(self, user_id):  # noqa: ARG002
        return _SUMMARY_DTO.average_score


def _override_app():
    app.dependency_overrides[get_analytics_repository] = lambda: FakeAnalyticsRepository()
    app.dependency_overrides[get_user_learning_summary_use_case] = (
        lambda: GetUserLearningSummaryUseCase(FakeAnalyticsRepository())
    )


def test_get_learning_summary_endpoint_returns_summary() -> None:
    _override_app()
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        f"/api/v1/analytics/users/{STUDENT_USER_ID}/learning-summary",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 200
    data = response.json()
    assert data["total_competences"] == 5
    assert data["competences_by_status"]["NOT_STARTED"] == 2
    assert data["total_routes"] == 2
    assert data["total_exercises_submitted"] == 10
    assert data["total_evaluations"] == 5
    assert data["average_score"] == 72.5


def test_get_learning_summary_endpoint_requires_auth() -> None:
    _override_app()
    client = TestClient(app)

    response = client.get(f"/api/v1/analytics/users/{STUDENT_USER_ID}/learning-summary")

    app.dependency_overrides.clear()
    assert response.status_code == 401


def test_get_learning_summary_endpoint_student_forbids_other_user() -> None:
    _override_app()
    override_auth_student()
    client = TestClient(app)

    other_id = "00000000-0000-0000-0000-000000000000"
    response = client.get(
        f"/api/v1/analytics/users/{other_id}/learning-summary",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 403


def test_get_learning_summary_endpoint_teacher_allows_any_user() -> None:
    _override_app()
    override_auth_teacher()
    client = TestClient(app)

    other_id = "00000000-0000-0000-0000-000000000000"
    response = client.get(
        f"/api/v1/analytics/users/{other_id}/learning-summary",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["total_competences"] == 5
