from datetime import datetime, timezone
from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app
from app.modules.assessment.application.dto.assessment_dto import (
    EvaluationResultDTO,
    ExerciseDTO,
    StudentAnswerDTO,
)
from app.modules.assessment.domain.entities import (
    AnswerStatus,
    EvaluationLevel,
    ExerciseDifficulty,
    ExerciseStatus,
    ExerciseType,
)
from app.modules.assessment.presentation.routes import (
    get_answer_evaluation_use_case,
    get_create_exercise_use_case,
    get_evaluate_and_sync_progress_use_case,
    get_exercise_use_case,
    get_list_exercises_use_case,
    get_list_user_answers_use_case,
    get_submit_student_answer_use_case,
)
from tests.helpers import override_auth_admin, override_auth_student, VALID_SESSION_HEADER


NOW = datetime(2026, 6, 1, tzinfo=timezone.utc)
COMPETENCE_ID = UUID("44444444-4444-4444-4444-444444444444")
EXERCISE_ID = UUID("77777777-7777-7777-7777-777777777777")
ANSWER_ID = UUID("88888888-8888-8888-8888-888888888888")
USER_ID = UUID("11111111-1111-1111-1111-111111111111")


class FakeCreateExerciseUseCase:
    def execute(self, dto):
        return ExerciseDTO(
            id=EXERCISE_ID,
            competence_id=dto.competence_id,
            title=dto.title,
            instructions=dto.instructions,
            exercise_type=dto.exercise_type,
            difficulty=dto.difficulty,
            status=ExerciseStatus.ACTIVE,
            created_at=NOW,
            updated_at=NOW,
        )


class FakeListExercisesUseCase:
    def execute(self, *, offset=0, limit=50, competence_id=None, active_only=True):
        return [
            ExerciseDTO(
                id=EXERCISE_ID,
                competence_id=COMPETENCE_ID,
                title="Ejercicio de variables",
                instructions="Explica como declarar una variable en Python.",
                exercise_type=ExerciseType.CONCEPTUAL,
                difficulty=ExerciseDifficulty.BASIC,
                status=ExerciseStatus.ACTIVE,
                created_at=NOW,
                updated_at=NOW,
            )
        ]


class FakeGetExerciseUseCase:
    def execute(self, exercise_id):
        return ExerciseDTO(
            id=exercise_id,
            competence_id=COMPETENCE_ID,
            title="Ejercicio de variables",
            instructions="Explica como declarar una variable en Python.",
            exercise_type=ExerciseType.CONCEPTUAL,
            difficulty=ExerciseDifficulty.BASIC,
            status=ExerciseStatus.ACTIVE,
            created_at=NOW,
            updated_at=NOW,
        )


class FakeSubmitStudentAnswerUseCase:
    def execute(self, dto):
        return StudentAnswerDTO(
            id=ANSWER_ID,
            exercise_id=dto.exercise_id,
            user_id=dto.user_id,
            answer_text=dto.answer_text,
            status=AnswerStatus.SUBMITTED,
            submitted_at=NOW,
            updated_at=NOW,
        )


class FakeListUserAnswersUseCase:
    def execute(self, user_id):
        return [
            StudentAnswerDTO(
                id=ANSWER_ID,
                exercise_id=EXERCISE_ID,
                user_id=user_id,
                answer_text="Una variable almacena un valor reutilizable.",
                status=AnswerStatus.SUBMITTED,
                submitted_at=NOW,
                updated_at=NOW,
            )
        ]


class FakeEvaluateStudentAnswerUseCase:
    def execute(self, dto):
        return EvaluationResultDTO(
            id=UUID("99999999-9999-9999-9999-999999999999"),
            answer_id=dto.answer_id,
            score=dto.score,
            level=dto.level,
            feedback_summary=dto.feedback_summary,
            evaluated_at=NOW,
        )


class FakeGetAnswerEvaluationUseCase:
    def execute(self, answer_id):
        return EvaluationResultDTO(
            id=UUID("99999999-9999-9999-9999-999999999999"),
            answer_id=answer_id,
            score=88,
            level=EvaluationLevel.MASTERED,
            feedback_summary="Buen dominio conceptual con explicacion clara.",
            evaluated_at=NOW,
        )


def test_create_exercise_endpoint_returns_201() -> None:
    app.dependency_overrides[get_create_exercise_use_case] = FakeCreateExerciseUseCase
    override_auth_admin()
    client = TestClient(app)

    response = client.post(
        "/api/v1/assessment/exercises",
        json={
            "competence_id": str(COMPETENCE_ID),
            "title": "Ejercicio de variables",
            "instructions": "Explica como declarar una variable en Python.",
            "exercise_type": "CONCEPTUAL",
            "difficulty": "BASIC",
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 201
    assert response.json()["status"] == "ACTIVE"


def test_create_exercise_endpoint_validates_payload() -> None:
    app.dependency_overrides[get_create_exercise_use_case] = FakeCreateExerciseUseCase
    override_auth_admin()
    client = TestClient(app)

    response = client.post(
        "/api/v1/assessment/exercises",
        json={
            "competence_id": str(COMPETENCE_ID),
            "title": "No",
            "instructions": "short",
            "exercise_type": "UNKNOWN",
            "difficulty": "BASIC",
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 422


def test_list_exercises_endpoint_returns_items() -> None:
    app.dependency_overrides[get_list_exercises_use_case] = FakeListExercisesUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get("/api/v1/assessment/exercises?offset=0&limit=10", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()[0]["title"] == "Ejercicio de variables"


def test_get_exercise_endpoint_returns_item() -> None:
    app.dependency_overrides[get_exercise_use_case] = FakeGetExerciseUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get(f"/api/v1/assessment/exercises/{EXERCISE_ID}", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["id"] == str(EXERCISE_ID)


def test_submit_answer_endpoint_returns_201() -> None:
    app.dependency_overrides[get_submit_student_answer_use_case] = FakeSubmitStudentAnswerUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.post(
        "/api/v1/assessment/answers",
        json={
            "exercise_id": str(EXERCISE_ID),
            "user_id": str(USER_ID),
            "answer_text": "Una variable almacena un valor reutilizable.",
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 201
    assert response.json()["status"] == "SUBMITTED"


def test_list_user_answers_endpoint_returns_answers() -> None:
    app.dependency_overrides[get_list_user_answers_use_case] = FakeListUserAnswersUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get(f"/api/v1/assessment/users/{USER_ID}/answers", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()[0]["user_id"] == str(USER_ID)


def test_evaluate_answer_endpoint_returns_201() -> None:
    app.dependency_overrides[get_evaluate_and_sync_progress_use_case] = FakeEvaluateStudentAnswerUseCase
    override_auth_admin()
    client = TestClient(app)

    response = client.post(
        "/api/v1/assessment/evaluations",
        json={
            "answer_id": str(ANSWER_ID),
            "score": 88,
            "level": "MASTERED",
            "feedback_summary": "Buen dominio conceptual con explicacion clara.",
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 201
    assert response.json()["score"] == 88


def test_evaluate_answer_endpoint_validates_score() -> None:
    app.dependency_overrides[get_evaluate_and_sync_progress_use_case] = FakeEvaluateStudentAnswerUseCase
    override_auth_admin()
    client = TestClient(app)

    response = client.post(
        "/api/v1/assessment/evaluations",
        json={
            "answer_id": str(ANSWER_ID),
            "score": 101,
            "level": "MASTERED",
            "feedback_summary": "Buen dominio conceptual con explicacion clara.",
        },
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 422


def test_get_answer_evaluation_endpoint_returns_result() -> None:
    app.dependency_overrides[get_answer_evaluation_use_case] = FakeGetAnswerEvaluationUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get(f"/api/v1/assessment/answers/{ANSWER_ID}/evaluation", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["level"] == "MASTERED"
