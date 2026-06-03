from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app
from app.modules.assessment.application.errors import ExerciseNotFoundError
from app.modules.assessment.presentation.routes import get_exercise_use_case
from app.shared.errors import OLIConflictError
from tests.helpers import override_auth_student, VALID_SESSION_HEADER

EXERCISE_ID = UUID("77777777-7777-7777-7777-777777777777")


class FakeNotFoundUseCase:
    def execute(self, exercise_id):
        raise ExerciseNotFoundError(f"Ejercicio no encontrado: {exercise_id}")


class FakeConflictUseCase:
    def execute(self, exercise_id):
        raise OLIConflictError("Conflicto de prueba")


def test_global_handler_maps_not_found_to_404_with_code() -> None:
    app.dependency_overrides[get_exercise_use_case] = FakeNotFoundUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get(f"/api/v1/assessment/exercises/{EXERCISE_ID}", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 404
    body = response.json()
    assert body["code"] == "ExerciseNotFoundError"
    assert "no encontrado" in body["detail"]


def test_global_handler_maps_conflict_to_409_with_code() -> None:
    app.dependency_overrides[get_exercise_use_case] = FakeConflictUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get(f"/api/v1/assessment/exercises/{EXERCISE_ID}", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 409
    assert response.json()["code"] == "OLIConflictError"
