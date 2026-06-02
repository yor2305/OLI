from app.modules.assessment.application.dto.assessment_dto import (
    EvaluateStudentAnswerDTO,
    EvaluationResultDTO,
)
from app.modules.assessment.application.errors import (
    EvaluationResultAlreadyExistsError,
    EvaluationScoreInvalidError,
    StudentAnswerNotFoundError,
)
from app.modules.assessment.domain.entities import EvaluationResult
from app.modules.assessment.domain.errors import InvalidEvaluationScoreError
from app.modules.assessment.domain.repositories import (
    EvaluationResultRepository,
    StudentAnswerRepository,
)


class EvaluateStudentAnswerUseCase:
    def __init__(
        self,
        answer_repository: StudentAnswerRepository,
        result_repository: EvaluationResultRepository,
    ) -> None:
        self._answer_repository = answer_repository
        self._result_repository = result_repository

    def execute(self, dto: EvaluateStudentAnswerDTO) -> EvaluationResultDTO:
        answer = self._answer_repository.find_by_id(dto.answer_id)
        if answer is None:
            raise StudentAnswerNotFoundError(f"Respuesta no encontrada: {dto.answer_id}")

        if self._result_repository.find_by_answer_id(dto.answer_id) is not None:
            raise EvaluationResultAlreadyExistsError(
                f"La respuesta ya tiene evaluacion: {dto.answer_id}"
            )

        try:
            result = EvaluationResult(
                answer_id=dto.answer_id,
                score=dto.score,
                level=dto.level,
                feedback_summary=dto.feedback_summary.strip(),
            )
        except InvalidEvaluationScoreError as e:
            raise EvaluationScoreInvalidError(str(e)) from e

        saved = self._result_repository.create(result)
        self._answer_repository.mark_evaluated(answer.mark_evaluated())
        return EvaluationResultDTO.from_entity(saved)
