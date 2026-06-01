from collections.abc import Sequence
from uuid import UUID

from app.modules.learning.application.dto.learning_path_dto import LearningPathDTO
from app.modules.learning.domain.repositories import LearningPathRepository


class ListLearningPathsByUserUseCase:
    def __init__(self, path_repository: LearningPathRepository) -> None:
        self._path_repository = path_repository

    def execute(self, user_id: UUID) -> Sequence[LearningPathDTO]:
        paths = self._path_repository.list_by_user(user_id)
        return [LearningPathDTO.from_entity(path) for path in paths]
