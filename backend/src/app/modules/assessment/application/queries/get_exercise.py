from uuid import UUID

from app.modules.assessment.application.dto.assessment_dto import ExerciseDTO
from app.modules.assessment.application.errors import ExerciseNotFoundError
from app.modules.assessment.domain.repositories import ExerciseRepository


class GetExerciseUseCase:
    def __init__(self, exercise_repository: ExerciseRepository) -> None:
        self._exercise_repository = exercise_repository

    def execute(self, exercise_id: UUID) -> ExerciseDTO:
        exercise = self._exercise_repository.find_by_id(exercise_id)
        if exercise is None:
            raise ExerciseNotFoundError(f"Ejercicio no encontrado: {exercise_id}")
        return ExerciseDTO.from_entity(exercise)
