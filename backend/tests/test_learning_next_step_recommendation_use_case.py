from datetime import datetime, timezone
from uuid import UUID

from app.modules.learning.application.queries.get_learning_next_step_recommendation import (
    GetLearningNextStepRecommendationUseCase,
)
from app.modules.learning.domain.entities import (
    Competence,
    CompetenceLevel,
    LearningPath,
    LearningPathStatus,
    LearningProgress,
    LearningProgressStatus,
    LearningRecommendationAction,
    LearningRecommendationPriority,
)

USER_ID = UUID("11111111-1111-1111-1111-111111111111")
PATH_ID = UUID("55555555-5555-5555-5555-555555555555")
COMPETENCE_ID = UUID("44444444-4444-4444-4444-444444444444")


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


class InMemoryCompetenceRepository:
    def __init__(self, competences: list[Competence]) -> None:
        self.competences = competences

    def create(self, competence):
        return competence

    def find_by_id(self, competence_id: UUID):
        return next((item for item in self.competences if item.id == competence_id), None)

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


def build_progress(status: LearningProgressStatus, evidence_count: int) -> LearningProgress:
    now = datetime(2026, 6, 2, tzinfo=timezone.utc)
    return LearningProgress(
        id=UUID(int=evidence_count + 10),
        user_id=USER_ID,
        path_id=PATH_ID,
        competence_id=COMPETENCE_ID,
        status=status,
        evidence_count=evidence_count,
        created_at=now,
        updated_at=now,
    )


def build_competence() -> Competence:
    now = datetime(2026, 6, 2, tzinfo=timezone.utc)
    return Competence(
        id=COMPETENCE_ID,
        code="VAR_INTRO",
        name="Variables",
        description="Comprender variables y asignacion de valores.",
        domain="PROGRAMMING",
        level=CompetenceLevel.BASIC,
        created_at=now,
        updated_at=now,
    )


def build_use_case(progress_items: list[LearningProgress], paths: list[LearningPath] | None = None):
    return GetLearningNextStepRecommendationUseCase(
        InMemoryPathRepository(paths if paths is not None else [build_path()]),
        InMemoryProgressRepository(progress_items),
        InMemoryCompetenceRepository([build_competence()]),
    )


def test_next_step_recommends_route_creation_when_user_has_no_paths() -> None:
    use_case = build_use_case([], paths=[])

    result = use_case.execute(USER_ID)

    assert result.action == LearningRecommendationAction.CREATE_ROUTE
    assert result.priority == LearningRecommendationPriority.HIGH
    assert result.competence_id is None


def test_next_step_prioritizes_reinforcement() -> None:
    use_case = build_use_case([
        build_progress(LearningProgressStatus.IN_PROGRESS, 1),
        build_progress(LearningProgressStatus.IN_REINFORCEMENT, 2),
    ])

    result = use_case.execute(USER_ID)

    assert result.action == LearningRecommendationAction.REINFORCE
    assert result.priority == LearningRecommendationPriority.HIGH
    assert result.competence_name == "Variables"


def test_next_step_recommends_advanced_assessment_when_all_progress_is_mastered() -> None:
    use_case = build_use_case([build_progress(LearningProgressStatus.MASTERED, 3)])

    result = use_case.execute(USER_ID)

    assert result.action == LearningRecommendationAction.ADVANCED_ASSESSMENT
    assert result.priority == LearningRecommendationPriority.MEDIUM
    assert result.progress_id is None
