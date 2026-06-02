from app.modules.assessment.application.dto.assessment_dto import CreateExerciseDTO, ExerciseDTO
from app.modules.assessment.application.errors import AssessmentCompetenceNotFoundError
from app.modules.assessment.domain.entities import Exercise
from app.modules.assessment.domain.repositories import ExerciseRepository
from app.modules.learning.domain.repositories import CompetenceRepository


class CreateExerciseUseCase:
    def __init__(
        self,
        exercise_repository: ExerciseRepository,
        competence_repository: CompetenceRepository,
    ) -> None:
        self._exercise_repository = exercise_repository
        self._competence_repository = competence_repository

    def execute(self, dto: CreateExerciseDTO) -> ExerciseDTO:
        if self._competence_repository.find_by_id(dto.competence_id) is None:
            raise AssessmentCompetenceNotFoundError(
                f"Competencia no encontrada: {dto.competence_id}"
            )

        exercise = Exercise(
            competence_id=dto.competence_id,
            title=dto.title.strip(),
            instructions=dto.instructions.strip(),
            exercise_type=dto.exercise_type,
            difficulty=dto.difficulty,
        )
        return ExerciseDTO.from_entity(self._exercise_repository.create(exercise))
