from datetime import datetime, timezone
from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app
from app.modules.identity.application.dto.role_dto import RoleDTO
from app.modules.identity.application.dto.session_dto import SessionDTO
from app.modules.identity.application.dto.user_dto import UserDTO
from app.modules.identity.domain.entities import UserStatus
from app.modules.identity.presentation.routes import (
    get_authenticate_use_case,
    get_create_user_use_case,
    get_role_catalog_use_case,
)
from tests.helpers import VALID_SESSION_HEADER

_ENDPOINTS_WITH_AUTH: list[tuple[str, str, str]] = [
    ("GET", "/api/v1/identity/users", "list_users"),
    ("PATCH", "/api/v1/identity/users/11111111-1111-1111-1111-111111111111/status", "update_user_status"),
    ("POST", "/api/v1/identity/sessions/22222222-2222-2222-2222-222222222222/end", "end_session"),
    ("POST", "/api/v1/learning/competences", "create_competence"),
    ("GET", "/api/v1/learning/competences", "list_competences"),
    ("POST", "/api/v1/learning/paths", "create_learning_path"),
    ("GET", "/api/v1/learning/users/11111111-1111-1111-1111-111111111111/diagnostic-summary", "diagnostic_summary"),
    ("GET", "/api/v1/learning/users/11111111-1111-1111-1111-111111111111/next-step-recommendation", "next_step_recommendation"),
    ("GET", "/api/v1/learning/paths/55555555-5555-5555-5555-555555555555/details", "path_details"),
    ("PATCH", "/api/v1/learning/progress/66666666-6666-6666-6666-666666666666", "update_progress"),
    ("POST", "/api/v1/assessment/exercises", "create_exercise"),
    ("GET", "/api/v1/assessment/exercises", "list_exercises"),
    ("POST", "/api/v1/assessment/evaluations", "evaluate_answer"),
]


def test_protected_endpoints_reject_missing_session() -> None:
    client = TestClient(app)

    for method, path, name in _ENDPOINTS_WITH_AUTH:
        body = None
        if name in ("create_competence",):
            body = {"code": "TEST", "name": "Test", "description": "Test", "domain": "TEST", "level": "BASIC"}
        elif name == "create_learning_path":
            body = {"user_id": str(UUID(int=1)), "title": "Test", "objective": "Test objective", "competence_ids": []}
        elif name == "update_progress":
            body = {"status": "IN_PROGRESS", "evidence_type": "manual", "evidence_summary": "Test"}
        elif name == "create_exercise":
            body = {"competence_id": str(UUID(int=4)), "title": "Test", "instructions": "Test instructions", "exercise_type": "CONCEPTUAL", "difficulty": "BASIC"}
        elif name == "evaluate_answer":
            body = {"answer_id": str(UUID(int=8)), "score": 80, "level": "MASTERED", "feedback_summary": "Good"}
        elif name == "update_user_status":
            body = {"status": "ACTIVE"}

        response = client.request(method, path, json=body)

        assert response.status_code == 401, \
            f"Protected endpoint {method} {path} ({name}) returned {response.status_code} instead of 401"


def test_auth_endpoint_rejects_invalid_session_header() -> None:
    client = TestClient(app)

    response = client.get(
        "/api/v1/identity/users",
        headers={"X-Session-Id": "not-a-uuid"},
    )

    assert response.status_code == 401
