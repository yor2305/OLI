from datetime import datetime, timezone
from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app
from app.modules.learning.application.dto.competence_dto import CompetenceDTO
from app.modules.learning.domain.entities import CompetenceLevel
from app.modules.learning.presentation.routes import (
    get_create_competence_use_case,
    get_list_competences_use_case,
)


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


def test_create_competence_endpoint_returns_201() -> None:
    app.dependency_overrides[get_create_competence_use_case] = FakeCreateCompetenceUseCase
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
    )

    app.dependency_overrides.clear()
    assert response.status_code == 201
    assert response.json()["code"] == "PROG-VARS"


def test_create_competence_endpoint_validates_payload() -> None:
    app.dependency_overrides[get_create_competence_use_case] = FakeCreateCompetenceUseCase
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
    )

    app.dependency_overrides.clear()
    assert response.status_code == 422


def test_list_competences_endpoint_returns_catalog() -> None:
    app.dependency_overrides[get_list_competences_use_case] = FakeListCompetencesUseCase
    client = TestClient(app)

    response = client.get("/api/v1/learning/competences?offset=0&limit=10&domain=PROGRAMMING")

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()[0]["domain"] == "PROGRAMMING"
