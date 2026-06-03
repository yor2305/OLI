"""E2E integration tests exercising a full learning flow via the real database.

Prerequisites:
- Docker postgres container running (oli-postgres)
- Alembic migrations applied
- Seed data loaded (admin@oli.com / student@oli.com / teacher@oli.com)
"""

import uuid
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client() -> TestClient:
    app.state.limiter.enabled = False
    return TestClient(app)


def _login(client: TestClient, email: str, password: str) -> str:
    resp = client.post("/api/v1/identity/sessions", json={
        "email": email,
        "password": password,
    })
    assert resp.status_code == 200, f"Login failed for {email}: {resp.text}"
    session_id = resp.json()["id"]
    return session_id


def test_full_learning_flow_end_to_end(client: TestClient) -> None:
    """Log in as admin, create student, admin creates competence + path + exercise,
    student answers, admin evaluates."""
    admin_session = _login(client, "admin@oli.com", "admin123")
    admin_headers = {"X-Session-Id": admin_session}

    # Get student role UUID
    roles_resp = client.get("/api/v1/identity/roles")
    assert roles_resp.status_code == 200
    roles = roles_resp.json()
    student_role = next(r for r in roles if r["code"] == "STUDENT")

    unique_email = f"e2e_{uuid.uuid4().hex[:8]}@test.com"

    # 1. Create a student user
    create_user_resp = client.post(
        "/api/v1/identity/users",
        json={
            "full_name": "E2E Student",
            "email": unique_email,
            "password": "test1234",
            "role_id": student_role["id"],
        },
        headers=admin_headers,
    )
    assert create_user_resp.status_code == 201, f"User creation failed: {create_user_resp.text}"
    student_id = UUID(create_user_resp.json()["id"])

    # 2. List competences
    comps_resp = client.get(
        "/api/v1/learning/competences",
        headers=admin_headers,
    )
    assert comps_resp.status_code == 200
    competences = comps_resp.json()
    assert len(competences) > 0
    first_comp = competences[0]

    # 3. Create a learning path for the student
    path_resp = client.post(
        "/api/v1/learning/paths",
        json={
            "user_id": str(student_id),
            "title": "E2E Test Path",
            "objective": "Test full flow",
            "competence_ids": [first_comp["id"]],
        },
        headers=admin_headers,
    )
    assert path_resp.status_code == 201, f"Path creation failed: {path_resp.text}"
    path_id = UUID(path_resp.json()["id"])

    # 4. Create an exercise for the competence
    ex_resp = client.post(
        "/api/v1/assessment/exercises",
        json={
            "competence_id": first_comp["id"],
            "title": "E2E Exercise",
            "instructions": "Solve this test problem.",
            "exercise_type": "CONCEPTUAL",
            "difficulty": "BASIC",
        },
        headers=admin_headers,
    )
    assert ex_resp.status_code == 201, f"Exercise creation failed: {ex_resp.text}"
    exercise_id = UUID(ex_resp.json()["id"])

    # 5. Log in as student and submit answer
    student_session = _login(client, unique_email, "test1234")
    student_headers = {"X-Session-Id": student_session}

    answer_resp = client.post(
        "/api/v1/assessment/answers",
        json={
            "exercise_id": str(exercise_id),
            "user_id": str(student_id),
            "answer_text": "This is my test answer.",
        },
        headers=student_headers,
    )
    assert answer_resp.status_code == 201, f"Answer submission failed: {answer_resp.text}"
    answer_id = UUID(answer_resp.json()["id"])

    # 6. Evaluate as admin
    eval_resp = client.post(
        "/api/v1/assessment/evaluations",
        json={
            "answer_id": str(answer_id),
            "score": 85,
            "level": "MASTERED",
            "feedback_summary": "Good work, but review section 2.",
        },
        headers=admin_headers,
    )
    assert eval_resp.status_code == 201, f"Evaluation failed: {eval_resp.text}"
    evaluation = eval_resp.json()
    assert evaluation["level"] in ("MASTERED", "IN_PROGRESS")

    # 7. Check learning summary for the student (as admin)
    summary_resp = client.get(
        f"/api/v1/analytics/users/{student_id}/learning-summary",
        headers=admin_headers,
    )
    assert summary_resp.status_code == 200
    summary = summary_resp.json()
    assert summary["total_competences"] >= 1
    assert summary["total_routes"] >= 1
    assert summary["total_exercises_submitted"] >= 1
    assert summary["total_evaluations"] >= 1
    assert summary["average_score"] is not None

    # 8. Student can view own summary
    student_summary_resp = client.get(
        f"/api/v1/analytics/users/{student_id}/learning-summary",
        headers=student_headers,
    )
    assert student_summary_resp.status_code == 200
    assert student_summary_resp.json()["total_routes"] >= 1

    # 9. Cleanup: delete the created student user
    # (No delete endpoint exists, so we skip cleanup beyond what the test tears down.)

    # 10. List agents and knowledge
    agents_resp = client.get("/api/v1/agents", headers=student_headers)
    assert agents_resp.status_code == 200
    assert len(agents_resp.json()) >= 3

    mcps_resp = client.get("/api/v1/knowledge/mcps", headers=student_headers)
    assert mcps_resp.status_code == 200
    assert len(mcps_resp.json()) >= 5
