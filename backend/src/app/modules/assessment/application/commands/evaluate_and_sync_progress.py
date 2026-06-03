from uuid import UUID

from app.modules.assessment.application.dto.assessment_dto import (
    EvaluateStudentAnswerDTO,
    EvaluationResultDTO,
)
from app.modules.assessment.application.errors import (
    EvaluationResultAlreadyExistsError,
    EvaluationScoreInvalidError,
    StudentAnswerNotFoundError,
)
from app.modules.assessment.domain.entities import EvaluationLevel, EvaluationResult
from app.modules.assessment.domain.errors import InvalidEvaluationScoreError
from app.modules.assessment.domain.repositories import (
    EvaluationResultRepository,
    ExerciseRepository,
    StudentAnswerRepository,
)
from app.shared.contracts.learning import (
    LearningProgressSyncCommand,
    LearningProgressSyncPort,
)


_EVALUATION_LEVEL_TO_PROGRESS_STATUS: dict[EvaluationLevel, str] = {
    EvaluationLevel.NEEDS_REINFORCEMENT: "IN_REINFORCEMENT",
    EvaluationLevel.IN_PROGRESS: "IN_PROGRESS",
    EvaluationLevel.MASTERED: "MASTERED",
}


class EvaluateAndSyncProgressUseCase:
    def __init__(
        self,
        answer_repository: StudentAnswerRepository,
        result_repository: EvaluationResultRepository,
        exercise_repository: ExerciseRepository,
        progress_sync: LearningProgressSyncPort,
    ) -> None:
        self._answer_repository = answer_repository
        self._result_repository = result_repository
        self._exercise_repository = exercise_repository
        self._progress_sync = progress_sync

    def execute(self, dto: EvaluateStudentAnswerDTO) -> EvaluationResultDTO:
        answer = self._answer_repository.find_by_id(dto.answer_id)
        if answer is None:
            raise StudentAnswerNotFoundError(
                f"Respuesta no encontrada: {dto.answer_id}"
            )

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

        self._try_sync_progress(answer.user_id, answer.exercise_id, dto)

        return EvaluationResultDTO.from_entity(saved)

    def _try_sync_progress(
        self,
        user_id: UUID,
        exercise_id: UUID,
        dto: EvaluateStudentAnswerDTO,
    ) -> None:
        exercise = self._exercise_repository.find_by_id(exercise_id)
        if exercise is None:
            return

        new_status = _EVALUATION_LEVEL_TO_PROGRESS_STATUS.get(dto.level)
        if new_status is None:
            return

        command = LearningProgressSyncCommand(
            user_id=user_id,
            competence_id=exercise.competence_id,
            status=new_status,
            evidence_type="ASSESSMENT",
            evidence_summary=dto.feedback_summary,
        )
        try:
            self._progress_sync.sync_from_assessment(command)
        except ValueError:
            pass
