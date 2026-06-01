from datetime import datetime, timezone
from uuid import UUID

import pytest

from app.modules.learning.application.commands.create_competence import CreateCompetenceUseCase
from app.modules.learning.application.dto.competence_dto import CreateCompetenceDTO
from app.modules.learning.application.errors import CompetenceCodeAlreadyExistsError
from app.modules.learning.domain.entities import Competence, CompetenceLevel


class InMemoryCompetenceRepository:
    def __init__(self) -> None:
        self._competences: list[Competence] = []

    def create(self, competence: Competence) -> Competence:
        now = datetime.now(timezone.utc)
        created = Competence(
            id=competence.id,
            code=competence.code,
            name=competence.name,
            description=competence.description,
            domain=competence.domain,
            level=competence.level,
            is_active=competence.is_active,
            created_at=now,
            updated_at=now,
        )
        self._competences.append(created)
        return created

    def find_by_id(self, competence_id: UUID) -> Competence | None:
        return next((c for c in self._competences if c.id == competence_id), None)

    def find_by_code(self, code: str) -> Competence | None:
        return next((c for c in self._competences if c.code == code), None)

    def list_all(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        domain: str | None = None,
        active_only: bool = True,
    ) -> list[Competence]:
        competences = self._competences
        if domain is not None:
            competences = [c for c in competences if c.domain == domain]
        if active_only:
            competences = [c for c in competences if c.is_active]
        return competences[offset : offset + limit]


def test_create_competence_normalizes_code_and_domain() -> None:
    repository = InMemoryCompetenceRepository()
    use_case = CreateCompetenceUseCase(repository)

    result = use_case.execute(
        CreateCompetenceDTO(
            code="prog-vars",
            name="Variables",
            description="Comprender variables en programación.",
            domain="programming",
            level=CompetenceLevel.BASIC,
        )
    )

    assert result.code == "PROG-VARS"
    assert result.domain == "PROGRAMMING"


def test_create_competence_rejects_duplicate_code() -> None:
    repository = InMemoryCompetenceRepository()
    use_case = CreateCompetenceUseCase(repository)
    dto = CreateCompetenceDTO(
        code="PROG-VARS",
        name="Variables",
        description="Comprender variables en programación.",
        domain="PROGRAMMING",
        level=CompetenceLevel.BASIC,
    )
    use_case.execute(dto)

    with pytest.raises(CompetenceCodeAlreadyExistsError, match="ya existe"):
        use_case.execute(dto)
