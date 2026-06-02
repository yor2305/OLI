from app.modules.assessment.application.dto.assessment_dto import (
    StudentAnswerDTO,
    SubmitStudentAnswerDTO,
)
from app.modules.assessment.application.errors import ExerciseNotFoundError
from app.modules.assessment.domain.entities import StudentAnswer
from app.modules.assessment.domain.repositories import ExerciseRepository, StudentAnswerRepository


class SubmitStudentAnswerUseCase:
    def __init__(
        self,
        exercise_repository: ExerciseRepository,
        answer_repository: StudentAnswerRepository,
    ) -> None:
        self._exercise_repository = exercise_repository
        self._answer_repository = answer_repository

    def execute(self, dto: SubmitStudentAnswerDTO) -> StudentAnswerDTO:
        if self._exercise_repository.find_by_id(dto.exercise_id) is None:
            raise ExerciseNotFoundError(f"Ejercicio no encontrado: {dto.exercise_id}")

        answer = StudentAnswer(
            exercise_id=dto.exercise_id,
            user_id=dto.user_id,
            answer_text=dto.answer_text.strip(),
        )
        return StudentAnswerDTO.from_entity(self._answer_repository.create(answer))
