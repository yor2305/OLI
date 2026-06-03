from datetime import datetime, timezone
from uuid import UUID

from app.modules.learning.application.queries.get_learning_diagnostic_summary import (
    GetLearningDiagnosticSummaryUseCase,
)
from app.modules.learning.domain.entities import (
    LearningDiagnosticLevel,
    LearningPath,
    LearningPathStatus,
    LearningProgress,
    LearningProgressStatus,
)


class InMemoryPathRepository:
    def __init__(self, paths: list[LearningPath]) -> None:
        self.paths = paths

    def create(self, path, competence_ids):
        return path

    def list_by_user(self, user_id: UUID):
        return [path for path in self.paths if path.user_id == user_id]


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


def build_path() -> LearningPath:
    now = datetime(2026, 6, 2, tzinfo=timezone.utc)
    return LearningPath(
        id=UUID("55555555-5555-5555-5555-555555555555"),
        user_id=UUID("11111111-1111-1111-1111-111111111111"),
        title="Ruta Python inicial",
        objective="Aprender fundamentos de programacion.",
        status=LearningPathStatus.ACTIVE,
        created_at=now,
        updated_at=now,
    )


def build_progress(status: LearningProgressStatus, evidence_count: int) -> LearningProgress:
    now = datetime(2026, 6, 2, tzinfo=timezone.utc)
    return LearningProgress(
        id=UUID(int=evidence_count + 10),
        user_id=UUID("11111111-1111-1111-1111-111111111111"),
        path_id=UUID("55555555-5555-5555-5555-555555555555"),
        competence_id=UUID(int=evidence_count + 20),
        status=status,
        evidence_count=evidence_count,
        created_at=now,
        updated_at=now,
    )


def test_diagnostic_summary_detects_missing_route() -> None:
    use_case = GetLearningDiagnosticSummaryUseCase(
        InMemoryPathRepository([]),
        InMemoryProgressRepository([]),
    )

    result = use_case.execute(UUID("11111111-1111-1111-1111-111111111111"))

    assert result.level == LearningDiagnosticLevel.NO_ROUTE
    assert result.total_paths == 0
    assert result.recommended_action == "Crear una ruta inicial con competencias base."


def test_diagnostic_summary_prioritizes_reinforcement() -> None:
    use_case = GetLearningDiagnosticSummaryUseCase(
        InMemoryPathRepository([build_path()]),
        InMemoryProgressRepository([
            build_progress(LearningProgressStatus.IN_REINFORCEMENT, 2),
            build_progress(LearningProgressStatus.IN_PROGRESS, 1),
        ]),
    )

    result = use_case.execute(UUID("11111111-1111-1111-1111-111111111111"))

    assert result.level == LearningDiagnosticLevel.NEEDS_REINFORCEMENT
    assert result.reinforcement_count == 1
    assert result.evidence_count == 3


def test_diagnostic_summary_detects_mastered_route() -> None:
    use_case = GetLearningDiagnosticSummaryUseCase(
        InMemoryPathRepository([build_path()]),
        InMemoryProgressRepository([
            build_progress(LearningProgressStatus.MASTERED, 2),
            build_progress(LearningProgressStatus.MASTERED, 3),
        ]),
    )

    result = use_case.execute(UUID("11111111-1111-1111-1111-111111111111"))

    assert result.level == LearningDiagnosticLevel.MASTERING
    assert result.mastered_count == 2
    assert result.evidence_count == 5
