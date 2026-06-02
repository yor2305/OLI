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
from app.modules.learning.application.dto.learning_path_dto import (
    UpdateLearningProgressDTO,
)
from app.modules.learning.application.commands.update_learning_progress import (
    UpdateLearningProgressUseCase,
)
from app.modules.learning.domain.entities import LearningProgressStatus
from app.modules.learning.domain.repositories import (
    LearningProgressRepository,
)


_EVALUATION_LEVEL_TO_PROGRESS_STATUS: dict[EvaluationLevel, LearningProgressStatus] = {
    EvaluationLevel.NEEDS_REINFORCEMENT: LearningProgressStatus.IN_REINFORCEMENT,
    EvaluationLevel.IN_PROGRESS: LearningProgressStatus.IN_PROGRESS,
    EvaluationLevel.MASTERED: LearningProgressStatus.MASTERED,
}


class EvaluateAndSyncProgressUseCase:
    def __init__(
        self,
        answer_repository: StudentAnswerRepository,
        result_repository: EvaluationResultRepository,
        exercise_repository: ExerciseRepository,
        progress_repository: LearningProgressRepository,
        update_progress_use_case: UpdateLearningProgressUseCase,
    ) -> None:
        self._answer_repository = answer_repository
        self._result_repository = result_repository
        self._exercise_repository = exercise_repository
        self._progress_repository = progress_repository
        self._update_progress_use_case = update_progress_use_case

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
        user_id: object,
        exercise_id: object,
        dto: EvaluateStudentAnswerDTO,
    ) -> None:
        exercise = self._exercise_repository.find_by_id(exercise_id)
        if exercise is None:
            return

        new_status = _EVALUATION_LEVEL_TO_PROGRESS_STATUS.get(dto.level)
        if new_status is None:
            return

        progress = self._progress_repository.find_by_user_and_competence(
            user_id, exercise.competence_id
        )
        if progress is None:
            return

        update_dto = UpdateLearningProgressDTO(
            progress_id=progress.id,
            status=new_status,
            evidence_type="ASSESSMENT",
            evidence_summary=dto.feedback_summary,
        )
        try:
            self._update_progress_use_case.execute(update_dto)
        except ValueError:
            pass
