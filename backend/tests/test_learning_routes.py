from datetime import datetime, timezone
from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app
from app.modules.learning.application.dto.competence_dto import CompetenceDTO
from app.modules.learning.application.dto.learning_path_dto import (
    LearningPathCompetenceProgressDTO,
    LearningPathDetailsDTO,
    LearningPathDTO,
    LearningProgressDTO,
)
from app.modules.learning.application.dto.diagnostic_dto import LearningDiagnosticSummaryDTO
from app.modules.learning.application.dto.recommendation_dto import (
    LearningNextStepRecommendationDTO,
)
from app.modules.learning.domain.entities import (
    CompetenceLevel,
    LearningDiagnosticLevel,
    LearningPathStatus,
    LearningProgressStatus,
    LearningRecommendationAction,
    LearningRecommendationPriority,
)
from app.modules.learning.presentation.routes import (
    get_create_competence_use_case,
    get_learning_diagnostic_summary_use_case,
    get_learning_next_step_recommendation_use_case,
    get_learning_path_details_use_case,
    get_create_learning_path_use_case,
    get_list_competences_use_case,
    get_list_learning_paths_by_user_use_case,
    get_list_learning_progress_by_path_use_case,
    get_update_learning_progress_use_case,
)
from tests.helpers import override_auth_admin, override_auth_student, VALID_SESSION_HEADER


class FakeCreateCompetenceUseCase:
    def execute(self, dto):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        return CompetenceDTO(
            id=UUID("44444444-4444-4444-4444-444444444444"),
            code=dto.code.upper(),
            name=dto.name,
            description=dto.description,
            domain=dto.domain.upper(),
            level=dto.level,
            is_active=True,
            created_at=now,
            updated_at=now,
        )


class FakeListCompetencesUseCase:
    def execute(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        domain: str | None = None,
        active_only: bool = True,
    ):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        competences = [
            CompetenceDTO(
                id=UUID("44444444-4444-4444-4444-444444444444"),
                code="PROG-VARS",
                name="Variables",
                description="Comprender variables en programación.",
                domain="PROGRAMMING",
                level=CompetenceLevel.BASIC,
                is_active=True,
                created_at=now,
                updated_at=now,
            )
        ]
        if domain is not None:
            competences = [c for c in competences if c.domain == domain.upper()]
        if active_only:
            competences = [c for c in competences if c.is_active]
        return competences[offset : offset + limit]


class FakeCreateLearningPathUseCase:
    def execute(self, dto):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        return LearningPathDTO(
            id=UUID("55555555-5555-5555-5555-555555555555"),
            user_id=dto.user_id,
            title=dto.title,
            objective=dto.objective,
            status=LearningPathStatus.ACTIVE,
            created_at=now,
            updated_at=now,
        )


class FakeListLearningPathsByUserUseCase:
    def execute(self, user_id: UUID):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        return [
            LearningPathDTO(
                id=UUID("55555555-5555-5555-5555-555555555555"),
                user_id=user_id,
                title="Ruta Python inicial",
                objective="Aprender fundamentos iniciales de programación.",
                status=LearningPathStatus.ACTIVE,
                created_at=now,
                updated_at=now,
            )
        ]


class FakeListLearningProgressByPathUseCase:
    def execute(self, path_id: UUID):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        return [
            LearningProgressDTO(
                id=UUID("66666666-6666-6666-6666-666666666666"),
                user_id=UUID("11111111-1111-1111-1111-111111111111"),
                path_id=path_id,
                competence_id=UUID("44444444-4444-4444-4444-444444444444"),
                status=LearningProgressStatus.NOT_STARTED,
                evidence_count=0,
                created_at=now,
                updated_at=now,
            )
        ]


class FakeGetLearningPathDetailsUseCase:
    def execute(self, path_id: UUID):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        return LearningPathDetailsDTO(
            id=path_id,
            user_id=UUID("11111111-1111-1111-1111-111111111111"),
            title="Ruta Python inicial",
            objective="Aprender fundamentos iniciales de programación.",
            status=LearningPathStatus.ACTIVE,
            created_at=now,
            updated_at=now,
            competences=[
                LearningPathCompetenceProgressDTO(
                    sequence_order=1,
                    competence_id=UUID("44444444-4444-4444-4444-444444444444"),
                    competence_code="PROG-VARS",
                    competence_name="Variables",
                    competence_description="Comprender variables en programación.",
                    competence_domain="PROGRAMMING",
                    competence_level="BASIC",
                    progress_id=UUID("66666666-6666-6666-6666-666666666666"),
                    progress_status=LearningProgressStatus.NOT_STARTED,
                    evidence_count=0,
                )
            ],
        )


class FakeOtherUserLearningPathDetailsUseCase(FakeGetLearningPathDetailsUseCase):
    def execute(self, path_id: UUID):
        details = super().execute(path_id)
        return LearningPathDetailsDTO(
            id=details.id,
            user_id=UUID("33333333-3333-3333-3333-333333333333"),
            title=details.title,
            objective=details.objective,
            status=details.status,
            created_at=details.created_at,
            updated_at=details.updated_at,
            competences=details.competences,
        )


class FakeGetLearningDiagnosticSummaryUseCase:
    def execute(self, user_id: UUID):
        return LearningDiagnosticSummaryDTO(
            user_id=user_id,
            level=LearningDiagnosticLevel.ACTIVE,
            summary="El estudiante esta avanzando en la ruta con progreso verificable.",
            recommended_action="Continuar la siguiente competencia pendiente y registrar evidencia.",
            total_paths=1,
            total_progress_items=2,
            mastered_count=0,
            in_progress_count=1,
            reinforcement_count=0,
            not_started_count=1,
            evidence_count=1,
        )


class FakeGetLearningNextStepRecommendationUseCase:
    def execute(self, user_id: UUID):
        return LearningNextStepRecommendationDTO(
            user_id=user_id,
            action=LearningRecommendationAction.CONTINUE_PRACTICE,
            priority=LearningRecommendationPriority.MEDIUM,
            title="Continuar Variables",
            description="Comprender variables en programación.",
            reason="La competencia esta iniciada y necesita mas evidencia.",
            competence_id=UUID("44444444-4444-4444-4444-444444444444"),
            competence_name="Variables",
            competence_description="Comprender variables en programación.",
            progress_id=UUID("66666666-6666-6666-6666-666666666666"),
            path_id=UUID("55555555-5555-5555-5555-555555555555"),
        )


class FakeUpdateLearningProgressUseCase:
    def execute(self, dto, *, requester_id=None, is_privileged=False):
        now = datetime(2026, 6, 1, tzinfo=timezone.utc)
        return LearningProgressDTO(
            id=dto.progress_id,
            user_id=UUID("11111111-1111-1111-1111-111111111111"),
            path_id=UUID("55555555-5555-5555-5555-555555555555"),
            competence_id=UUID("44444444-4444-4444-4444-444444444444"),
            status=dto.status,
            evidence_count=1,
            created_at=now,
            updated_at=now,
        )


def test_create_competence_endpoint_returns_201() -> None:
    app.dependency_overrides[get_create_competence_use_case] = FakeCreateCompetenceUseCase
    override_auth_admin()
    client = TestClient(app)

    response = client.post(
        "/api/v1/learning/competences",
        json={
            "code": "prog-vars",
            "name": "Variables",
            "description": "Comprender variables en programación.",
            "domain": "programming",
            "level": "BASIC",
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 201
    assert response.json()["code"] == "PROG-VARS"


def test_create_competence_endpoint_validates_payload() -> None:
    app.dependency_overrides[get_create_competence_use_case] = FakeCreateCompetenceUseCase
    override_auth_admin()
    client = TestClient(app)

    response = client.post(
        "/api/v1/learning/competences",
        json={
            "code": "!",
            "name": "No",
            "description": "short",
            "domain": "ai",
            "level": "UNKNOWN",
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 422


def test_list_competences_endpoint_returns_catalog() -> None:
    app.dependency_overrides[get_list_competences_use_case] = FakeListCompetencesUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get("/api/v1/learning/competences?offset=0&limit=10&domain=PROGRAMMING", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()[0]["domain"] == "PROGRAMMING"


def test_create_learning_path_endpoint_returns_201() -> None:
    app.dependency_overrides[get_create_learning_path_use_case] = FakeCreateLearningPathUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.post(
        "/api/v1/learning/paths",
        json={
            "user_id": "11111111-1111-1111-1111-111111111111",
            "title": "Ruta Python inicial",
            "objective": "Aprender fundamentos iniciales de programación.",
            "competence_ids": ["44444444-4444-4444-4444-444444444444"],
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 201
    assert response.json()["status"] == "ACTIVE"


def test_create_learning_path_endpoint_forbids_other_user() -> None:
    app.dependency_overrides[get_create_learning_path_use_case] = FakeCreateLearningPathUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.post(
        "/api/v1/learning/paths",
        json={
            "user_id": "33333333-3333-3333-3333-333333333333",
            "title": "Ruta para otro usuario",
            "objective": "Intentar crear ruta de otro estudiante.",
            "competence_ids": ["44444444-4444-4444-4444-444444444444"],
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 403


def test_create_learning_path_endpoint_validates_payload() -> None:
    app.dependency_overrides[get_create_learning_path_use_case] = FakeCreateLearningPathUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.post(
        "/api/v1/learning/paths",
        json={
            "user_id": "11111111-1111-1111-1111-111111111111",
            "title": "No",
            "objective": "short",
            "competence_ids": [],
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 422


def test_list_learning_paths_by_user_endpoint_returns_paths() -> None:
    app.dependency_overrides[get_list_learning_paths_by_user_use_case] = (
        FakeListLearningPathsByUserUseCase
    )
    override_auth_student()
    client = TestClient(app)

    response = client.get("/api/v1/learning/users/11111111-1111-1111-1111-111111111111/paths", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()[0]["title"] == "Ruta Python inicial"


def test_list_learning_progress_by_path_endpoint_returns_progress() -> None:
    app.dependency_overrides[get_list_learning_progress_by_path_use_case] = (
        FakeListLearningProgressByPathUseCase
    )
    override_auth_student()
    client = TestClient(app)

    response = client.get("/api/v1/learning/paths/55555555-5555-5555-5555-555555555555/progress", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()[0]["status"] == "NOT_STARTED"


def test_get_learning_path_details_endpoint_returns_ordered_details() -> None:
    app.dependency_overrides[get_learning_path_details_use_case] = (
        FakeGetLearningPathDetailsUseCase
    )
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        "/api/v1/learning/paths/55555555-5555-5555-5555-555555555555/details",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["competences"][0]["sequence_order"] == 1
    assert response.json()["competences"][0]["competence_name"] == "Variables"


def test_get_learning_path_details_endpoint_forbids_other_student_path() -> None:
    app.dependency_overrides[get_learning_path_details_use_case] = (
        FakeOtherUserLearningPathDetailsUseCase
    )
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        "/api/v1/learning/paths/55555555-5555-5555-5555-555555555555/details",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 403


def test_get_learning_diagnostic_summary_endpoint_returns_summary() -> None:
    app.dependency_overrides[get_learning_diagnostic_summary_use_case] = (
        FakeGetLearningDiagnosticSummaryUseCase
    )
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        "/api/v1/learning/users/11111111-1111-1111-1111-111111111111/diagnostic-summary",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["level"] == "ACTIVE"
    assert response.json()["recommended_action"] == "Continuar la siguiente competencia pendiente y registrar evidencia."


def test_get_learning_diagnostic_summary_endpoint_forbids_other_student() -> None:
    app.dependency_overrides[get_learning_diagnostic_summary_use_case] = (
        FakeGetLearningDiagnosticSummaryUseCase
    )
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        "/api/v1/learning/users/33333333-3333-3333-3333-333333333333/diagnostic-summary",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 403


def test_get_learning_next_step_recommendation_endpoint_returns_recommendation() -> None:
    app.dependency_overrides[get_learning_next_step_recommendation_use_case] = (
        FakeGetLearningNextStepRecommendationUseCase
    )
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        "/api/v1/learning/users/11111111-1111-1111-1111-111111111111/next-step-recommendation",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["action"] == "CONTINUE_PRACTICE"
    assert response.json()["competence_name"] == "Variables"


def test_get_learning_next_step_recommendation_endpoint_forbids_other_student() -> None:
    app.dependency_overrides[get_learning_next_step_recommendation_use_case] = (
        FakeGetLearningNextStepRecommendationUseCase
    )
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        "/api/v1/learning/users/33333333-3333-3333-3333-333333333333/next-step-recommendation",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 403


def test_update_learning_progress_endpoint_returns_updated_progress() -> None:
    app.dependency_overrides[get_update_learning_progress_use_case] = FakeUpdateLearningProgressUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.patch(
        "/api/v1/learning/progress/66666666-6666-6666-6666-666666666666",
        json={
            "status": "IN_PROGRESS",
            "evidence_type": "manual",
            "evidence_summary": "El estudiante inicio la competencia con ejercicio guiado.",
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["status"] == "IN_PROGRESS"
    assert response.json()["evidence_count"] == 1


def test_update_learning_progress_endpoint_validates_payload() -> None:
    app.dependency_overrides[get_update_learning_progress_use_case] = FakeUpdateLearningProgressUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.patch(
        "/api/v1/learning/progress/66666666-6666-6666-6666-666666666666",
        json={
            "status": "UNKNOWN",
            "evidence_type": "!",
            "evidence_summary": "short",
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 422
