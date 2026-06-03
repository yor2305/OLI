from app.modules.learning.application.commands.update_learning_progress import (
    UpdateLearningProgressUseCase,
)
from app.modules.learning.application.dto.learning_path_dto import UpdateLearningProgressDTO
from app.modules.learning.domain.entities import LearningProgressStatus
from app.modules.learning.domain.repositories import LearningProgressRepository
from app.shared.contracts.learning import LearningProgressSyncCommand


class LearningProgressSyncService:
    def __init__(
        self,
        progress_repository: LearningProgressRepository,
        update_progress_use_case: UpdateLearningProgressUseCase,
    ) -> None:
        self._progress_repository = progress_repository
        self._update_progress_use_case = update_progress_use_case

    def sync_from_assessment(self, command: LearningProgressSyncCommand) -> None:
        progress = self._progress_repository.find_by_user_and_competence(
            command.user_id,
            command.competence_id,
        )
        if progress is None:
            return

        update_dto = UpdateLearningProgressDTO(
            progress_id=progress.id,
            status=LearningProgressStatus(command.status),
            evidence_type=command.evidence_type,
            evidence_summary=command.evidence_summary,
        )
        self._update_progress_use_case.execute(update_dto)
