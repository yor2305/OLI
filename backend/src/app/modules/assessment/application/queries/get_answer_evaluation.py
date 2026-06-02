from uuid import UUID

from app.modules.assessment.application.dto.assessment_dto import EvaluationResultDTO
from app.modules.assessment.application.errors import StudentAnswerNotFoundError
from app.modules.assessment.domain.repositories import EvaluationResultRepository


class GetAnswerEvaluationUseCase:
    def __init__(self, result_repository: EvaluationResultRepository) -> None:
        self._result_repository = result_repository

    def execute(self, answer_id: UUID) -> EvaluationResultDTO:
        result = self._result_repository.find_by_answer_id(answer_id)
        if result is None:
            raise StudentAnswerNotFoundError(f"Evaluacion no encontrada para respuesta: {answer_id}")
        return EvaluationResultDTO.from_entity(result)
