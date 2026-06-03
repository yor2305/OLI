from datetime import datetime, timezone
from uuid import UUID

import pytest

from app.modules.learning.application.commands.update_learning_progress import (
    UpdateLearningProgressUseCase,
)
from app.modules.learning.application.dto.learning_path_dto import UpdateLearningProgressDTO
from app.modules.learning.application.errors import (
    LearningProgressForbiddenError,
    LearningProgressNotFoundError,
    LearningProgressTransitionNotAllowedError,
)
from app.modules.learning.domain.entities import (
    LearningProgress,
    LearningProgressEvidence,
    LearningProgressStatus,
)


class InMemoryProgressRepository:
    def __init__(self, progress: LearningProgress | None) -> None:
        self.progress = progress
        self.evidence: list[LearningProgressEvidence] = []

    def create_initial_for_path(self, *, user_id, path_id, competence_ids):
        return []

    def list_by_path(self, path_id):
        return [self.progress] if self.progress and self.progress.path_id == path_id else []

    def find_by_id(self, progress_id: UUID) -> LearningProgress | None:
        if self.progress is None or self.progress.id != progress_id:
            return None
        return self.progress

    def update(self, progress: LearningProgress) -> LearningProgress:
        now = datetime.now(timezone.utc)
        self.progress = LearningProgress(
            id=progress.id,
            user_id=progress.user_id,
            path_id=progress.path_id,
            competence_id=progress.competence_id,
            status=progress.status,
            evidence_count=progress.evidence_count,
            created_at=progress.created_at,
            updated_at=now,
        )
        return self.progress

    def add_evidence(self, evidence: LearningProgressEvidence) -> LearningProgressEvidence:
        self.evidence.append(evidence)
        return evidence


def build_progress(status: LearningProgressStatus = LearningProgressStatus.NOT_STARTED) -> LearningProgress:
    now = datetime.now(timezone.utc)
    return LearningProgress(
        id=UUID("66666666-6666-6666-6666-666666666666"),
        user_id=UUID("11111111-1111-1111-1111-111111111111"),
        path_id=UUID("55555555-5555-5555-5555-555555555555"),
        competence_id=UUID("44444444-4444-4444-4444-444444444444"),
        status=status,
        evidence_count=0,
        created_at=now,
        updated_at=now,
    )


def test_update_learning_progress_records_evidence() -> None:
    repository = InMemoryProgressRepository(build_progress())
    use_case = UpdateLearningProgressUseCase(repository)

    result = use_case.execute(
        UpdateLearningProgressDTO(
            progress_id=UUID("66666666-6666-6666-6666-666666666666"),
            status=LearningProgressStatus.IN_PROGRESS,
            evidence_type="manual",
            evidence_summary="El estudiante inicio la competencia con ejercicio guiado.",
        )
    )

    assert result.status == LearningProgressStatus.IN_PROGRESS
    assert result.evidence_count == 1
    assert repository.evidence[0].previous_status == LearningProgressStatus.NOT_STARTED
    assert repository.evidence[0].new_status == LearningProgressStatus.IN_PROGRESS
    assert repository.evidence[0].evidence_type == "MANUAL"


def test_update_learning_progress_rejects_unknown_progress() -> None:
    use_case = UpdateLearningProgressUseCase(InMemoryProgressRepository(None))

    with pytest.raises(LearningProgressNotFoundError, match="Progreso no encontrado"):
        use_case.execute(
            UpdateLearningProgressDTO(
                progress_id=UUID("66666666-6666-6666-6666-666666666666"),
                status=LearningProgressStatus.IN_PROGRESS,
                evidence_type="MANUAL",
                evidence_summary="Intento de actualizar un progreso inexistente.",
            )
        )


def test_update_learning_progress_rejects_invalid_transition() -> None:
    use_case = UpdateLearningProgressUseCase(InMemoryProgressRepository(build_progress()))

    with pytest.raises(LearningProgressTransitionNotAllowedError, match="no permitida"):
        use_case.execute(
            UpdateLearningProgressDTO(
                progress_id=UUID("66666666-6666-6666-6666-666666666666"),
                status=LearningProgressStatus.MASTERED,
                evidence_type="MANUAL",
                evidence_summary="Intento de dominar sin progreso previo.",
            )
        )


def test_update_learning_progress_rejects_non_owner() -> None:
    use_case = UpdateLearningProgressUseCase(InMemoryProgressRepository(build_progress()))

    with pytest.raises(LearningProgressForbiddenError, match="permiso"):
        use_case.execute(
            UpdateLearningProgressDTO(
                progress_id=UUID("66666666-6666-6666-6666-666666666666"),
                status=LearningProgressStatus.IN_PROGRESS,
                evidence_type="MANUAL",
                evidence_summary="Intento de actualizar progreso de otro usuario.",
            ),
            requester_id=UUID("99999999-9999-9999-9999-999999999999"),
            is_privileged=False,
        )


def test_update_learning_progress_allows_privileged_non_owner() -> None:
    use_case = UpdateLearningProgressUseCase(InMemoryProgressRepository(build_progress()))

    result = use_case.execute(
        UpdateLearningProgressDTO(
            progress_id=UUID("66666666-6666-6666-6666-666666666666"),
            status=LearningProgressStatus.IN_PROGRESS,
            evidence_type="MANUAL",
            evidence_summary="Un docente registra evidencia del estudiante.",
        ),
        requester_id=UUID("99999999-9999-9999-9999-999999999999"),
        is_privileged=True,
    )

    assert result.status == LearningProgressStatus.IN_PROGRESS
