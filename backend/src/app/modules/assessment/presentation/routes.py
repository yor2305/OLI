from collections.abc import Sequence
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.modules.assessment.application.commands.create_exercise import CreateExerciseUseCase
from app.modules.assessment.application.commands.evaluate_and_sync_progress import (
    EvaluateAndSyncProgressUseCase,
)
from app.modules.assessment.application.commands.submit_student_answer import (
    SubmitStudentAnswerUseCase,
)
from app.modules.assessment.application.dto.assessment_dto import (
    CreateExerciseDTO,
    EvaluateStudentAnswerDTO,
    EvaluationResultDTO,
    ExerciseDTO,
    StudentAnswerDTO,
    SubmitStudentAnswerDTO,
)
from app.modules.assessment.application.errors import (
    AssessmentCompetenceNotFoundError,
    EvaluationResultAlreadyExistsError,
    EvaluationScoreInvalidError,
    ExerciseNotFoundError,
    StudentAnswerNotFoundError,
)
from app.modules.assessment.application.queries.get_answer_evaluation import (
    GetAnswerEvaluationUseCase,
)
from app.modules.assessment.application.queries.list_exercises import ListExercisesUseCase
from app.modules.assessment.application.queries.list_user_answers import ListUserAnswersUseCase
from app.modules.assessment.infrastructure.persistence.repositories import (
    SqlAlchemyEvaluationResultRepository,
    SqlAlchemyExerciseRepository,
    SqlAlchemyStudentAnswerRepository,
)
from app.modules.assessment.presentation.schemas import (
    CreateExerciseRequest,
    EvaluateStudentAnswerRequest,
    EvaluationResultResponse,
    ExerciseResponse,
    ListExercisesQuery,
    StudentAnswerResponse,
    SubmitStudentAnswerRequest,
)
from app.modules.learning.application.commands.update_learning_progress import (
    UpdateLearningProgressUseCase,
)
from app.modules.learning.application.services.progress_sync import LearningProgressSyncService
from app.modules.learning.infrastructure.persistence.repositories import (
    SqlAlchemyCompetenceRepository,
    SqlAlchemyLearningProgressRepository,
)
from app.shared.authorization import AuthenticatedUser, get_current_user, require_role
from app.shared.db.session import get_db_session

router = APIRouter(prefix="/assessment", tags=["assessment"])


def get_create_exercise_use_case(session: Session = Depends(get_db_session)) -> CreateExerciseUseCase:
    return CreateExerciseUseCase(
        SqlAlchemyExerciseRepository(session),
        SqlAlchemyCompetenceRepository(session),
    )


def get_list_exercises_use_case(session: Session = Depends(get_db_session)) -> ListExercisesUseCase:
    return ListExercisesUseCase(SqlAlchemyExerciseRepository(session))


def get_submit_student_answer_use_case(
    session: Session = Depends(get_db_session),
) -> SubmitStudentAnswerUseCase:
    return SubmitStudentAnswerUseCase(
        SqlAlchemyExerciseRepository(session),
        SqlAlchemyStudentAnswerRepository(session),
    )


def get_list_user_answers_use_case(session: Session = Depends(get_db_session)) -> ListUserAnswersUseCase:
    return ListUserAnswersUseCase(SqlAlchemyStudentAnswerRepository(session))


def get_evaluate_and_sync_progress_use_case(
    session: Session = Depends(get_db_session),
) -> EvaluateAndSyncProgressUseCase:
    progress_repository = SqlAlchemyLearningProgressRepository(session)
    return EvaluateAndSyncProgressUseCase(
        answer_repository=SqlAlchemyStudentAnswerRepository(session),
        result_repository=SqlAlchemyEvaluationResultRepository(session),
        exercise_repository=SqlAlchemyExerciseRepository(session),
        progress_sync=LearningProgressSyncService(
            progress_repository=progress_repository,
            update_progress_use_case=UpdateLearningProgressUseCase(progress_repository),
        ),
    )


def get_answer_evaluation_use_case(
    session: Session = Depends(get_db_session),
) -> GetAnswerEvaluationUseCase:
    return GetAnswerEvaluationUseCase(SqlAlchemyEvaluationResultRepository(session))


@router.post("/exercises", response_model=ExerciseResponse, status_code=status.HTTP_201_CREATED)
def create_exercise(
    request: CreateExerciseRequest,
    use_case: CreateExerciseUseCase = Depends(get_create_exercise_use_case),
    _: AuthenticatedUser = Depends(require_role("ADMIN", "TEACHER")),
) -> ExerciseDTO:
    dto = CreateExerciseDTO(
        competence_id=request.competence_id,
        title=request.title,
        instructions=request.instructions,
        exercise_type=request.exercise_type,
        difficulty=request.difficulty,
    )
    try:
        return use_case.execute(dto)
    except AssessmentCompetenceNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get("/exercises", response_model=list[ExerciseResponse])
def list_exercises(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    competence_id: UUID | None = Query(default=None),
    active_only: bool = Query(default=True),
    use_case: ListExercisesUseCase = Depends(get_list_exercises_use_case),
    _: AuthenticatedUser = Depends(get_current_user),
) -> Sequence[ExerciseDTO]:
    query = ListExercisesQuery(
        offset=offset,
        limit=limit,
        competence_id=competence_id,
        active_only=active_only,
    )
    return use_case.execute(
        offset=query.offset,
        limit=query.limit,
        competence_id=query.competence_id,
        active_only=query.active_only,
    )


@router.post("/answers", response_model=StudentAnswerResponse, status_code=status.HTTP_201_CREATED)
def submit_student_answer(
    request: SubmitStudentAnswerRequest,
    use_case: SubmitStudentAnswerUseCase = Depends(get_submit_student_answer_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> StudentAnswerDTO:
    if current_user.role_code not in ("ADMIN", "TEACHER") and current_user.id != request.user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="No puedes enviar respuestas en nombre de otro usuario")
    dto = SubmitStudentAnswerDTO(
        exercise_id=request.exercise_id,
        user_id=request.user_id,
        answer_text=request.answer_text,
    )
    try:
        return use_case.execute(dto)
    except ExerciseNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get("/users/{user_id}/answers", response_model=list[StudentAnswerResponse])
def list_user_answers(
    user_id: UUID,
    use_case: ListUserAnswersUseCase = Depends(get_list_user_answers_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> Sequence[StudentAnswerDTO]:
    if current_user.role_code not in ("ADMIN", "TEACHER") and current_user.id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="No tienes permiso para ver estas respuestas")
    return use_case.execute(user_id)


@router.post("/evaluations", response_model=EvaluationResultResponse, status_code=status.HTTP_201_CREATED)
def evaluate_student_answer(
    request: EvaluateStudentAnswerRequest,
    use_case: EvaluateAndSyncProgressUseCase = Depends(get_evaluate_and_sync_progress_use_case),
    _: AuthenticatedUser = Depends(require_role("ADMIN", "TEACHER")),
) -> EvaluationResultDTO:
    dto = EvaluateStudentAnswerDTO(
        answer_id=request.answer_id,
        score=request.score,
        level=request.level,
        feedback_summary=request.feedback_summary,
    )
    try:
        return use_case.execute(dto)
    except StudentAnswerNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except EvaluationResultAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except EvaluationScoreInvalidError as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))


@router.get("/answers/{answer_id}/evaluation", response_model=EvaluationResultResponse)
def get_answer_evaluation(
    answer_id: UUID,
    use_case: GetAnswerEvaluationUseCase = Depends(get_answer_evaluation_use_case),
    _: AuthenticatedUser = Depends(get_current_user),
) -> EvaluationResultDTO:
    try:
        return use_case.execute(answer_id)
    except StudentAnswerNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
