from collections.abc import Sequence
from uuid import UUID

from app.modules.assessment.application.dto.assessment_dto import ExerciseDTO
from app.modules.assessment.domain.repositories import ExerciseRepository


class ListExercisesUseCase:
    def __init__(self, exercise_repository: ExerciseRepository) -> None:
        self._exercise_repository = exercise_repository

    def execute(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        competence_id: UUID | None = None,
        active_only: bool = True,
    ) -> Sequence[ExerciseDTO]:
        return [
            ExerciseDTO.from_entity(exercise)
            for exercise in self._exercise_repository.list_all(
                offset=offset,
                limit=limit,
                competence_id=competence_id,
                active_only=active_only,
            )
        ]
