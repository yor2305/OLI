from collections.abc import Sequence
from uuid import UUID

from app.modules.learning.application.dto.learning_path_dto import LearningProgressDTO
from app.modules.learning.domain.repositories import LearningProgressRepository


class ListLearningProgressByPathUseCase:
    def __init__(self, progress_repository: LearningProgressRepository) -> None:
        self._progress_repository = progress_repository

    def execute(self, path_id: UUID) -> Sequence[LearningProgressDTO]:
        progress = self._progress_repository.list_by_path(path_id)
        return [LearningProgressDTO.from_entity(item) for item in progress]
