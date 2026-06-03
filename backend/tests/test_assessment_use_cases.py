from datetime import datetime, timezone
from uuid import UUID

import pytest

from app.modules.assessment.application.commands.create_exercise import CreateExerciseUseCase
from app.modules.assessment.application.commands.evaluate_and_sync_progress import (
    EvaluateAndSyncProgressUseCase,
)
from app.modules.assessment.application.commands.evaluate_student_answer import (
    EvaluateStudentAnswerUseCase,
)
from app.modules.assessment.application.commands.submit_student_answer import (
    SubmitStudentAnswerUseCase,
)
from app.modules.assessment.application.dto.assessment_dto import (
    CreateExerciseDTO,
    EvaluateStudentAnswerDTO,
    SubmitStudentAnswerDTO,
)
from app.modules.assessment.application.errors import (
    AssessmentCompetenceNotFoundError,
    EvaluationResultAlreadyExistsError,
    ExerciseNotFoundError,
)
from app.modules.assessment.domain.entities import (
    AnswerStatus,
    EvaluationLevel,
    EvaluationResult,
    Exercise,
    ExerciseDifficulty,
    ExerciseStatus,
    ExerciseType,
    StudentAnswer,
)
from app.modules.learning.application.commands.update_learning_progress import (
    UpdateLearningProgressUseCase,
)
from app.modules.learning.application.services.progress_sync import LearningProgressSyncService
from app.modules.learning.domain.entities import (
    Competence,
    CompetenceLevel,
    LearningProgress,
    LearningProgressEvidence,
    LearningProgressStatus,
)


NOW = datetime(2026, 6, 1, tzinfo=timezone.utc)
COMPETENCE_ID = UUID("44444444-4444-4444-4444-444444444444")
EXERCISE_ID = UUID("77777777-7777-7777-7777-777777777777")
ANSWER_ID = UUID("88888888-8888-8888-8888-888888888888")
USER_ID = UUID("11111111-1111-1111-1111-111111111111")


class InMemoryCompetenceRepository:
    def __init__(self, competence: Competence | None) -> None:
        self.competence = competence

    def create(self, competence):
        return competence

    def find_by_id(self, competence_id: UUID):
        return self.competence if self.competence and self.competence.id == competence_id else None

    def find_by_code(self, code: str):
        return None

    def list_all(self, *, offset=0, limit=50, domain=None, active_only=True):
        return [self.competence] if self.competence else []


class InMemoryExerciseRepository:
    def __init__(self, exercise: Exercise | None = None) -> None:
        self.exercise = exercise

    def create(self, exercise: Exercise) -> Exercise:
        self.exercise = Exercise(
            id=EXERCISE_ID,
            competence_id=exercise.competence_id,
            title=exercise.title,
            instructions=exercise.instructions,
            exercise_type=exercise.exercise_type,
            difficulty=exercise.difficulty,
            status=ExerciseStatus.ACTIVE,
            created_at=NOW,
            updated_at=NOW,
        )
        return self.exercise

    def find_by_id(self, exercise_id: UUID) -> Exercise | None:
        return self.exercise if self.exercise and self.exercise.id == exercise_id else None

    def list_all(self, *, offset=0, limit=50, competence_id=None, active_only=True):
        return [self.exercise] if self.exercise else []


class InMemoryAnswerRepository:
    def __init__(self, answer: StudentAnswer | None = None) -> None:
        self.answer = answer

    def create(self, answer: StudentAnswer) -> StudentAnswer:
        self.answer = StudentAnswer(
            id=ANSWER_ID,
            exercise_id=answer.exercise_id,
            user_id=answer.user_id,
            answer_text=answer.answer_text,
            status=AnswerStatus.SUBMITTED,
            submitted_at=NOW,
            updated_at=NOW,
        )
        return self.answer

    def find_by_id(self, answer_id: UUID) -> StudentAnswer | None:
        return self.answer if self.answer and self.answer.id == answer_id else None

    def list_by_user(self, user_id: UUID):
        return [self.answer] if self.answer and self.answer.user_id == user_id else []

    def mark_evaluated(self, answer: StudentAnswer) -> StudentAnswer:
        self.answer = StudentAnswer(
            id=answer.id,
            exercise_id=answer.exercise_id,
            user_id=answer.user_id,
            answer_text=answer.answer_text,
            status=AnswerStatus.EVALUATED,
            submitted_at=answer.submitted_at,
            updated_at=NOW,
        )
        return self.answer


class InMemoryEvaluationResultRepository:
    def __init__(self, result: EvaluationResult | None = None) -> None:
        self.result = result

    def create(self, result: EvaluationResult) -> EvaluationResult:
        self.result = EvaluationResult(
            id=UUID("99999999-9999-9999-9999-999999999999"),
            answer_id=result.answer_id,
            score=result.score,
            level=result.level,
            feedback_summary=result.feedback_summary,
            evaluated_at=NOW,
        )
        return self.result

    def find_by_answer_id(self, answer_id: UUID) -> EvaluationResult | None:
        return self.result if self.result and self.result.answer_id == answer_id else None


def build_competence() -> Competence:
    return Competence(
        id=COMPETENCE_ID,
        code="PROG-VARS",
        name="Variables",
        description="Comprender variables en programacion.",
        domain="PROGRAMMING",
        level=CompetenceLevel.BASIC,
        created_at=NOW,
        updated_at=NOW,
    )


def build_exercise() -> Exercise:
    return Exercise(
        id=EXERCISE_ID,
        competence_id=COMPETENCE_ID,
        title="Ejercicio de variables",
        instructions="Explica como declarar una variable.",
        exercise_type=ExerciseType.CONCEPTUAL,
        difficulty=ExerciseDifficulty.BASIC,
        created_at=NOW,
        updated_at=NOW,
    )


class InMemoryLearningProgressRepository:
    def __init__(self, progress: LearningProgress | None = None) -> None:
        self.progress = progress
        self.evidences: list[LearningProgressEvidence] = []
        self.update_count = 0

    def create_initial_for_path(self, *, user_id, path_id, competence_ids):
        return []

    def list_by_path(self, path_id):
        return [self.progress] if self.progress else []

    def find_by_id(self, progress_id):
        return self.progress if self.progress and self.progress.id == progress_id else None

    def find_by_user_and_competence(self, user_id, competence_id):
        return self.progress if self.progress else None

    def update(self, progress):
        self.progress = progress
        self.update_count += 1
        return progress

    def add_evidence(self, evidence):
        self.evidences.append(evidence)
        return evidence


def build_learning_progress() -> LearningProgress:
    return LearningProgress(
        id=UUID("66666666-6666-6666-6666-666666666666"),
        user_id=USER_ID,
        path_id=UUID("55555555-5555-5555-5555-555555555555"),
        competence_id=COMPETENCE_ID,
        status=LearningProgressStatus.IN_PROGRESS,
        evidence_count=0,
        created_at=NOW,
        updated_at=NOW,
    )


def build_answer() -> StudentAnswer:
    return StudentAnswer(
        id=ANSWER_ID,
        exercise_id=EXERCISE_ID,
        user_id=USER_ID,
        answer_text="Una variable almacena un valor reutilizable.",
        submitted_at=NOW,
        updated_at=NOW,
    )


def test_create_exercise_requires_existing_competence() -> None:
    use_case = CreateExerciseUseCase(InMemoryExerciseRepository(), InMemoryCompetenceRepository(None))

    with pytest.raises(AssessmentCompetenceNotFoundError):
        use_case.execute(
            CreateExerciseDTO(
                competence_id=COMPETENCE_ID,
                title="Ejercicio de variables",
                instructions="Explica como declarar una variable.",
                exercise_type=ExerciseType.CONCEPTUAL,
                difficulty=ExerciseDifficulty.BASIC,
            )
        )


def test_create_exercise_returns_exercise() -> None:
    use_case = CreateExerciseUseCase(
        InMemoryExerciseRepository(),
        InMemoryCompetenceRepository(build_competence()),
    )

    result = use_case.execute(
        CreateExerciseDTO(
            competence_id=COMPETENCE_ID,
            title="Ejercicio de variables",
            instructions="Explica como declarar una variable.",
            exercise_type=ExerciseType.CONCEPTUAL,
            difficulty=ExerciseDifficulty.BASIC,
        )
    )

    assert result.id == EXERCISE_ID
    assert result.status == ExerciseStatus.ACTIVE


def test_submit_answer_requires_existing_exercise() -> None:
    use_case = SubmitStudentAnswerUseCase(InMemoryExerciseRepository(None), InMemoryAnswerRepository())

    with pytest.raises(ExerciseNotFoundError):
        use_case.execute(
            SubmitStudentAnswerDTO(
                exercise_id=EXERCISE_ID,
                user_id=USER_ID,
                answer_text="Respuesta del estudiante.",
            )
        )


def test_submit_answer_returns_submitted_answer() -> None:
    use_case = SubmitStudentAnswerUseCase(
        InMemoryExerciseRepository(build_exercise()),
        InMemoryAnswerRepository(),
    )

    result = use_case.execute(
        SubmitStudentAnswerDTO(
            exercise_id=EXERCISE_ID,
            user_id=USER_ID,
            answer_text="Respuesta del estudiante.",
        )
    )

    assert result.id == ANSWER_ID
    assert result.status == AnswerStatus.SUBMITTED


def test_evaluate_answer_marks_answer_as_evaluated() -> None:
    answer_repository = InMemoryAnswerRepository(build_answer())
    use_case = EvaluateStudentAnswerUseCase(answer_repository, InMemoryEvaluationResultRepository())

    result = use_case.execute(
        EvaluateStudentAnswerDTO(
            answer_id=ANSWER_ID,
            score=88,
            level=EvaluationLevel.MASTERED,
            feedback_summary="Buen dominio conceptual con explicacion clara.",
        )
    )

    assert result.score == 88
    assert result.level == EvaluationLevel.MASTERED
    assert answer_repository.answer.status == AnswerStatus.EVALUATED


def test_evaluate_answer_rejects_duplicate_result() -> None:
    existing = EvaluationResult(
        answer_id=ANSWER_ID,
        score=70,
        level=EvaluationLevel.IN_PROGRESS,
        feedback_summary="Evaluacion previa existente.",
        evaluated_at=NOW,
    )
    use_case = EvaluateStudentAnswerUseCase(
        InMemoryAnswerRepository(build_answer()),
        InMemoryEvaluationResultRepository(existing),
    )

    with pytest.raises(EvaluationResultAlreadyExistsError):
        use_case.execute(
            EvaluateStudentAnswerDTO(
                answer_id=ANSWER_ID,
                score=90,
                level=EvaluationLevel.MASTERED,
                feedback_summary="Intento de segunda evaluacion para la misma respuesta.",
            )
        )


def test_evaluate_and_sync_creates_evaluation_and_updates_progress() -> None:
    answer_repo = InMemoryAnswerRepository(build_answer())
    result_repo = InMemoryEvaluationResultRepository()
    exercise_repo = InMemoryExerciseRepository(build_exercise())
    progress_repo = InMemoryLearningProgressRepository(build_learning_progress())
    update_use_case = UpdateLearningProgressUseCase(progress_repo)
    progress_sync = LearningProgressSyncService(progress_repo, update_use_case)
    use_case = EvaluateAndSyncProgressUseCase(
        answer_repo, result_repo, exercise_repo, progress_sync,
    )

    result = use_case.execute(
        EvaluateStudentAnswerDTO(
            answer_id=ANSWER_ID,
            score=88,
            level=EvaluationLevel.MASTERED,
            feedback_summary="Buen dominio conceptual.",
        )
    )

    assert result.score == 88
    assert result.level == EvaluationLevel.MASTERED
    assert answer_repo.answer.status == AnswerStatus.EVALUATED
    assert progress_repo.update_count == 1
    assert progress_repo.progress.status == LearningProgressStatus.MASTERED
    assert len(progress_repo.evidences) == 1
    assert progress_repo.evidences[0].evidence_type == "ASSESSMENT"
    assert progress_repo.evidences[0].new_status == LearningProgressStatus.MASTERED


def test_evaluate_and_sync_skips_progress_when_no_exercise() -> None:
    answer_repo = InMemoryAnswerRepository(build_answer())
    result_repo = InMemoryEvaluationResultRepository()
    exercise_repo = InMemoryExerciseRepository(None)
    progress_repo = InMemoryLearningProgressRepository(build_learning_progress())
    update_use_case = UpdateLearningProgressUseCase(progress_repo)
    progress_sync = LearningProgressSyncService(progress_repo, update_use_case)
    use_case = EvaluateAndSyncProgressUseCase(
        answer_repo, result_repo, exercise_repo, progress_sync,
    )

    result = use_case.execute(
        EvaluateStudentAnswerDTO(
            answer_id=ANSWER_ID,
            score=70,
            level=EvaluationLevel.IN_PROGRESS,
            feedback_summary="Evaluacion sin progreso asociado.",
        )
    )

    assert result.score == 70
    assert progress_repo.update_count == 0


def test_evaluate_and_sync_skips_progress_when_no_progress_record() -> None:
    answer_repo = InMemoryAnswerRepository(build_answer())
    result_repo = InMemoryEvaluationResultRepository()
    exercise_repo = InMemoryExerciseRepository(build_exercise())
    progress_repo = InMemoryLearningProgressRepository(None)
    update_use_case = UpdateLearningProgressUseCase(progress_repo)
    progress_sync = LearningProgressSyncService(progress_repo, update_use_case)
    use_case = EvaluateAndSyncProgressUseCase(
        answer_repo, result_repo, exercise_repo, progress_sync,
    )

    result = use_case.execute(
        EvaluateStudentAnswerDTO(
            answer_id=ANSWER_ID,
            score=60,
            level=EvaluationLevel.NEEDS_REINFORCEMENT,
            feedback_summary="Evaluacion sin progreso asociado.",
        )
    )

    assert result.score == 60
    assert progress_repo.update_count == 0


def test_evaluate_and_sync_still_returns_evaluation_when_duplicate() -> None:
    existing = EvaluationResult(
        answer_id=ANSWER_ID, score=70, level=EvaluationLevel.IN_PROGRESS,
        feedback_summary="Evaluacion previa.", evaluated_at=NOW,
    )
    answer_repo = InMemoryAnswerRepository(build_answer())
    result_repo = InMemoryEvaluationResultRepository(existing)
    exercise_repo = InMemoryExerciseRepository(build_exercise())
    progress_repo = InMemoryLearningProgressRepository(build_learning_progress())
    update_use_case = UpdateLearningProgressUseCase(progress_repo)
    progress_sync = LearningProgressSyncService(progress_repo, update_use_case)
    use_case = EvaluateAndSyncProgressUseCase(
        answer_repo, result_repo, exercise_repo, progress_sync,
    )

    with pytest.raises(EvaluationResultAlreadyExistsError):
        use_case.execute(
            EvaluateStudentAnswerDTO(
                answer_id=ANSWER_ID,
                score=90,
                level=EvaluationLevel.MASTERED,
                feedback_summary="Segundo intento de evaluacion.",
            )
        )
