from collections.abc import Sequence
from uuid import UUID

from app.modules.learning.application.dto.learning_path_dto import (
    CreateLearningPathDTO,
    LearningPathDTO,
)
from app.modules.learning.application.errors import CompetenceNotFoundError
from app.modules.learning.domain.entities import LearningPath
from app.modules.learning.domain.repositories import (
    CompetenceRepository,
    LearningPathRepository,
    LearningProgressRepository,
)


class CreateLearningPathUseCase:
    def __init__(
        self,
        competence_repository: CompetenceRepository,
        path_repository: LearningPathRepository,
        progress_repository: LearningProgressRepository,
    ) -> None:
        self._competence_repository = competence_repository
        self._path_repository = path_repository
        self._progress_repository = progress_repository

    def execute(self, dto: CreateLearningPathDTO) -> LearningPathDTO:
        competence_ids = self._deduplicate_competence_ids(dto.competence_ids)
        self._ensure_competences_exist(competence_ids)

        path = LearningPath(
            user_id=dto.user_id,
            title=dto.title.strip(),
            objective=dto.objective.strip(),
        )
        created = self._path_repository.create(path, competence_ids)
        self._progress_repository.create_initial_for_path(
            user_id=dto.user_id,
            path_id=created.id,
            competence_ids=competence_ids,
        )
        return LearningPathDTO.from_entity(created)

    @staticmethod
    def _deduplicate_competence_ids(competence_ids: Sequence[UUID]) -> list[UUID]:
        seen: set[UUID] = set()
        ordered_ids: list[UUID] = []
        for competence_id in competence_ids:
            if competence_id not in seen:
                seen.add(competence_id)
                ordered_ids.append(competence_id)
        return ordered_ids

    def _ensure_competences_exist(self, competence_ids: Sequence[UUID]) -> None:
        for competence_id in competence_ids:
            if self._competence_repository.find_by_id(competence_id) is None:
                raise CompetenceNotFoundError(f"Competencia no encontrada: {competence_id}")
