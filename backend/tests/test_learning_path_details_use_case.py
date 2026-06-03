from datetime import datetime, timezone
from uuid import UUID

import pytest

from app.modules.learning.application.errors import LearningPathNotFoundError
from app.modules.learning.application.queries.get_learning_path_details import (
    GetLearningPathDetailsUseCase,
)
from app.modules.learning.domain.entities import (
    Competence,
    CompetenceLevel,
    LearningPath,
    LearningPathCompetence,
    LearningPathStatus,
    LearningProgress,
    LearningProgressStatus,
)

USER_ID = UUID("11111111-1111-1111-1111-111111111111")
PATH_ID = UUID("55555555-5555-5555-5555-555555555555")
FIRST_COMPETENCE_ID = UUID("44444444-4444-4444-4444-444444444444")
SECOND_COMPETENCE_ID = UUID("77777777-7777-7777-7777-777777777777")


class InMemoryPathRepository:
    def __init__(self, paths: list[LearningPath], path_competences: list[LearningPathCompetence]) -> None:
        self.paths = paths
        self.path_competences = path_competences

    def create(self, path, competence_ids):
        return path

    def find_by_id(self, path_id: UUID):
        return next((path for path in self.paths if path.id == path_id), None)

    def list_by_user(self, user_id: UUID):
        return [path for path in self.paths if path.user_id == user_id]

    def list_competences_by_path(self, path_id: UUID):
        return [item for item in self.path_competences if item.path_id == path_id]


class InMemoryProgressRepository:
    def __init__(self, progress_items: list[LearningProgress]) -> None:
        self.progress_items = progress_items

    def create_initial_for_path(self, *, user_id, path_id, competence_ids):
        return []

    def list_by_path(self, path_id: UUID):
        return [item for item in self.progress_items if item.path_id == path_id]

    def list_by_user(self, user_id: UUID):
        return [item for item in self.progress_items if item.user_id == user_id]

    def find_by_id(self, progress_id: UUID):
        return next((item for item in self.progress_items if item.id == progress_id), None)

    def find_by_user_and_competence(self, user_id: UUID, competence_id: UUID):
        return next(
            (
                item
                for item in self.progress_items
                if item.user_id == user_id and item.competence_id == competence_id
            ),
            None,
        )

    def update(self, progress):
        return progress

    def add_evidence(self, evidence):
        return evidence


class InMemoryCompetenceRepository:
    def __init__(self, competences: list[Competence]) -> None:
        self.competences = competences

    def create(self, competence):
        return competence

    def find_by_id(self, competence_id: UUID):
        return next((item for item in self.competences if item.id == competence_id), None)

    def find_by_ids(self, competence_ids):
        id_set = set(competence_ids)
        return [item for item in self.competences if item.id in id_set]

    def find_by_code(self, code: str):
        return next((item for item in self.competences if item.code == code), None)

    def list_all(self, *, offset=0, limit=50, domain=None, active_only=True):
        return self.competences[offset : offset + limit]


def build_path() -> LearningPath:
    now = datetime(2026, 6, 2, tzinfo=timezone.utc)
    return LearningPath(
        id=PATH_ID,
        user_id=USER_ID,
        title="Ruta Python inicial",
        objective="Aprender fundamentos de programacion.",
        status=LearningPathStatus.ACTIVE,
        created_at=now,
        updated_at=now,
    )


def build_competence(competence_id: UUID, code: str, name: str) -> Competence:
    now = datetime(2026, 6, 2, tzinfo=timezone.utc)
    return Competence(
        id=competence_id,
        code=code,
        name=name,
        description=f"Comprender {name.lower()}.",
        domain="PROGRAMMING",
        level=CompetenceLevel.BASIC,
        created_at=now,
        updated_at=now,
    )


def build_progress(competence_id: UUID, status: LearningProgressStatus, evidence_count: int) -> LearningProgress:
    now = datetime(2026, 6, 2, tzinfo=timezone.utc)
    return LearningProgress(
        id=UUID(int=evidence_count + 10),
        user_id=USER_ID,
        path_id=PATH_ID,
        competence_id=competence_id,
        status=status,
        evidence_count=evidence_count,
        created_at=now,
        updated_at=now,
    )


def build_use_case(paths=None):
    return GetLearningPathDetailsUseCase(
        InMemoryPathRepository(
            paths if paths is not None else [build_path()],
            [
                LearningPathCompetence(PATH_ID, SECOND_COMPETENCE_ID, 2),
                LearningPathCompetence(PATH_ID, FIRST_COMPETENCE_ID, 1),
            ],
        ),
        InMemoryProgressRepository([
            build_progress(FIRST_COMPETENCE_ID, LearningProgressStatus.IN_PROGRESS, 1),
            build_progress(SECOND_COMPETENCE_ID, LearningProgressStatus.NOT_STARTED, 0),
        ]),
        InMemoryCompetenceRepository([
            build_competence(FIRST_COMPETENCE_ID, "VAR_INTRO", "Variables"),
            build_competence(SECOND_COMPETENCE_ID, "COND_BASIC", "Condicionales"),
        ]),
    )


def test_learning_path_details_returns_ordered_competences_with_progress() -> None:
    result = build_use_case().execute(PATH_ID)

    assert result.id == PATH_ID
    assert [item.sequence_order for item in result.competences] == [1, 2]
    assert result.competences[0].competence_name == "Variables"
    assert result.competences[0].progress_status == LearningProgressStatus.IN_PROGRESS
    assert result.competences[1].evidence_count == 0


def test_learning_path_details_raises_when_path_is_missing() -> None:
    with pytest.raises(LearningPathNotFoundError):
        build_use_case(paths=[]).execute(PATH_ID)
