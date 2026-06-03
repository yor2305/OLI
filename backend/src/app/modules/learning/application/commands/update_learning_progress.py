from uuid import UUID

from app.modules.learning.application.dto.learning_path_dto import (
    LearningProgressDTO,
    UpdateLearningProgressDTO,
)
from app.modules.learning.application.errors import (
    LearningProgressForbiddenError,
    LearningProgressNotFoundError,
    LearningProgressTransitionNotAllowedError,
)
from app.modules.learning.domain.entities import LearningProgressEvidence
from app.modules.learning.domain.errors import InvalidLearningProgressTransitionError
from app.modules.learning.domain.repositories import LearningProgressRepository


class UpdateLearningProgressUseCase:
    def __init__(self, progress_repository: LearningProgressRepository) -> None:
        self._progress_repository = progress_repository

    def execute(
        self,
        dto: UpdateLearningProgressDTO,
        *,
        requester_id: UUID | None = None,
        is_privileged: bool = False,
    ) -> LearningProgressDTO:
        current = self._progress_repository.find_by_id(dto.progress_id)
        if current is None:
            raise LearningProgressNotFoundError(f"Progreso no encontrado: {dto.progress_id}")

        if requester_id is not None and not is_privileged and current.user_id != requester_id:
            raise LearningProgressForbiddenError(
                "No tienes permiso para actualizar este progreso"
            )

        try:
            updated_progress = current.transition_to(dto.status)
        except InvalidLearningProgressTransitionError as e:
            raise LearningProgressTransitionNotAllowedError(str(e)) from e

        saved = self._progress_repository.update(updated_progress)
        self._progress_repository.add_evidence(
            LearningProgressEvidence(
                progress_id=saved.id,
                previous_status=current.status,
                new_status=saved.status,
                evidence_type=dto.evidence_type.strip().upper(),
                evidence_summary=dto.evidence_summary.strip(),
            )
        )
        return LearningProgressDTO.from_entity(saved)
