from datetime import datetime, timezone
from uuid import UUID

import pytest

from app.modules.learning.application.commands.create_learning_path import CreateLearningPathUseCase
from app.modules.learning.application.dto.learning_path_dto import CreateLearningPathDTO
from app.modules.learning.application.errors import CompetenceNotFoundError
from app.modules.learning.domain.entities import Competence, CompetenceLevel, LearningPath, LearningProgress


class InMemoryCompetenceRepository:
    def __init__(self, competences: list[Competence]) -> None:
        self._competences = competences

    def create(self, competence: Competence) -> Competence:
        return competence

    def find_by_id(self, competence_id: UUID) -> Competence | None:
        return next((c for c in self._competences if c.id == competence_id), None)

    def find_by_code(self, code: str) -> Competence | None:
        return next((c for c in self._competences if c.code == code), None)

    def list_all(self, *, offset=0, limit=50, domain=None, active_only=True):
        return self._competences[offset : offset + limit]


class InMemoryPathRepository:
    def __init__(self) -> None:
        self.paths: list[LearningPath] = []
        self.path_competences: list[UUID] = []

    def create(self, path: LearningPath, competence_ids) -> LearningPath:
        now = datetime.now(timezone.utc)
        created = LearningPath(
            id=path.id,
            user_id=path.user_id,
            title=path.title,
            objective=path.objective,
            status=path.status,
            created_at=now,
            updated_at=now,
        )
        self.paths.append(created)
        self.path_competences = list(competence_ids)
        return created

    def list_by_user(self, user_id: UUID):
        return [p for p in self.paths if p.user_id == user_id]


class InMemoryProgressRepository:
    def __init__(self) -> None:
        self.progress: list[LearningProgress] = []

    def create_initial_for_path(self, *, user_id: UUID, path_id: UUID, competence_ids):
        now = datetime.now(timezone.utc)
        self.progress = [
            LearningProgress(
                user_id=user_id,
                path_id=path_id,
                competence_id=competence_id,
                created_at=now,
                updated_at=now,
            )
            for competence_id in competence_ids
        ]
        return self.progress

    def list_by_path(self, path_id: UUID):
        return [p for p in self.progress if p.path_id == path_id]


def build_competence(competence_id: UUID) -> Competence:
    return Competence(
        id=competence_id,
        code="PROG-VARS",
        name="Variables",
        description="Comprender variables en programación.",
        domain="PROGRAMMING",
        level=CompetenceLevel.BASIC,
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )


def test_create_learning_path_creates_initial_progress() -> None:
    competence_id = UUID("44444444-4444-4444-4444-444444444444")
    competence_repo = InMemoryCompetenceRepository([build_competence(competence_id)])
    path_repo = InMemoryPathRepository()
    progress_repo = InMemoryProgressRepository()
    use_case = CreateLearningPathUseCase(competence_repo, path_repo, progress_repo)

    result = use_case.execute(
        CreateLearningPathDTO(
            user_id=UUID("11111111-1111-1111-1111-111111111111"),
            title="Ruta Python inicial",
            objective="Aprender fundamentos iniciales de programación.",
            competence_ids=[competence_id, competence_id],
        )
    )

    assert result.title == "Ruta Python inicial"
    assert path_repo.path_competences == [competence_id]
    assert len(progress_repo.progress) == 1


def test_create_learning_path_rejects_unknown_competence() -> None:
    use_case = CreateLearningPathUseCase(
        InMemoryCompetenceRepository([]),
        InMemoryPathRepository(),
        InMemoryProgressRepository(),
    )

    with pytest.raises(CompetenceNotFoundError, match="Competencia no encontrada"):
        use_case.execute(
            CreateLearningPathDTO(
                user_id=UUID("11111111-1111-1111-1111-111111111111"),
                title="Ruta Python inicial",
                objective="Aprender fundamentos iniciales de programación.",
                competence_ids=[UUID("44444444-4444-4444-4444-444444444444")],
            )
        )
