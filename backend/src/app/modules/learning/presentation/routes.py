from collections.abc import Sequence
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.modules.learning.application.commands.create_competence import CreateCompetenceUseCase
from app.modules.learning.application.commands.create_learning_path import CreateLearningPathUseCase
from app.modules.learning.application.commands.update_learning_progress import (
    UpdateLearningProgressUseCase,
)
from app.modules.learning.application.dto.competence_dto import (
    CompetenceDTO,
    CreateCompetenceDTO,
)
from app.modules.learning.application.dto.learning_path_dto import (
    CreateLearningPathDTO,
    LearningPathDetailsDTO,
    LearningPathDTO,
    LearningProgressDTO,
    UpdateLearningProgressDTO,
)
from app.modules.learning.application.dto.diagnostic_dto import LearningDiagnosticSummaryDTO
from app.modules.learning.application.dto.recommendation_dto import (
    LearningNextStepRecommendationDTO,
)
from app.modules.learning.application.queries.list_competences import ListCompetencesUseCase
from app.modules.learning.application.queries.get_learning_diagnostic_summary import (
    GetLearningDiagnosticSummaryUseCase,
)
from app.modules.learning.application.queries.get_learning_next_step_recommendation import (
    GetLearningNextStepRecommendationUseCase,
)
from app.modules.learning.application.queries.get_learning_path_details import (
    GetLearningPathDetailsUseCase,
)
from app.modules.learning.application.queries.list_learning_paths import (
    ListLearningPathsByUserUseCase,
)
from app.modules.learning.application.queries.list_learning_progress import (
    ListLearningProgressByPathUseCase,
)
from app.modules.learning.infrastructure.persistence.repositories import (
    SqlAlchemyCompetenceRepository,
    SqlAlchemyLearningPathRepository,
    SqlAlchemyLearningProgressRepository,
)
from app.modules.learning.presentation.schemas import (
    CompetenceResponse,
    CreateCompetenceRequest,
    CreateLearningPathRequest,
    LearningPathResponse,
    LearningDiagnosticSummaryResponse,
    LearningPathDetailsResponse,
    LearningNextStepRecommendationResponse,
    LearningProgressResponse,
    ListCompetencesQuery,
    UpdateLearningProgressRequest,
)
from app.shared.authorization import (
    PRIVILEGED_ROLES,
    AuthenticatedUser,
    ensure_owner_or_role,
    get_current_user,
    require_role,
)
from app.shared.db.session import get_db_session

router = APIRouter(prefix="/learning", tags=["learning"])


def get_create_competence_use_case(
    session: Session = Depends(get_db_session),
) -> CreateCompetenceUseCase:
    return CreateCompetenceUseCase(SqlAlchemyCompetenceRepository(session))


def get_list_competences_use_case(
    session: Session = Depends(get_db_session),
) -> ListCompetencesUseCase:
    return ListCompetencesUseCase(SqlAlchemyCompetenceRepository(session))


def get_create_learning_path_use_case(
    session: Session = Depends(get_db_session),
) -> CreateLearningPathUseCase:
    return CreateLearningPathUseCase(
        SqlAlchemyCompetenceRepository(session),
        SqlAlchemyLearningPathRepository(session),
        SqlAlchemyLearningProgressRepository(session),
    )


def get_list_learning_paths_by_user_use_case(
    session: Session = Depends(get_db_session),
) -> ListLearningPathsByUserUseCase:
    return ListLearningPathsByUserUseCase(SqlAlchemyLearningPathRepository(session))


def get_list_learning_progress_by_path_use_case(
    session: Session = Depends(get_db_session),
) -> ListLearningProgressByPathUseCase:
    return ListLearningProgressByPathUseCase(SqlAlchemyLearningProgressRepository(session))


def get_learning_diagnostic_summary_use_case(
    session: Session = Depends(get_db_session),
) -> GetLearningDiagnosticSummaryUseCase:
    return GetLearningDiagnosticSummaryUseCase(
        SqlAlchemyLearningPathRepository(session),
        SqlAlchemyLearningProgressRepository(session),
    )


def get_learning_next_step_recommendation_use_case(
    session: Session = Depends(get_db_session),
) -> GetLearningNextStepRecommendationUseCase:
    return GetLearningNextStepRecommendationUseCase(
        SqlAlchemyLearningPathRepository(session),
        SqlAlchemyLearningProgressRepository(session),
        SqlAlchemyCompetenceRepository(session),
    )


def get_learning_path_details_use_case(
    session: Session = Depends(get_db_session),
) -> GetLearningPathDetailsUseCase:
    return GetLearningPathDetailsUseCase(
        SqlAlchemyLearningPathRepository(session),
        SqlAlchemyLearningProgressRepository(session),
        SqlAlchemyCompetenceRepository(session),
    )


def get_update_learning_progress_use_case(
    session: Session = Depends(get_db_session),
) -> UpdateLearningProgressUseCase:
    return UpdateLearningProgressUseCase(SqlAlchemyLearningProgressRepository(session))


@router.post(
    "/competences",
    response_model=CompetenceResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_competence(
    request: CreateCompetenceRequest,
    use_case: CreateCompetenceUseCase = Depends(get_create_competence_use_case),
    _: AuthenticatedUser = Depends(require_role("ADMIN", "TEACHER")),
) -> CompetenceDTO:
    dto = CreateCompetenceDTO(
        code=request.code,
        name=request.name,
        description=request.description,
        domain=request.domain,
        level=request.level,
    )
    return use_case.execute(dto)


@router.get("/competences", response_model=list[CompetenceResponse])
def list_competences(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    domain: str | None = Query(default=None, min_length=3, max_length=80),
    active_only: bool = Query(default=True),
    use_case: ListCompetencesUseCase = Depends(get_list_competences_use_case),
    _: AuthenticatedUser = Depends(get_current_user),
) -> Sequence[CompetenceDTO]:
    query = ListCompetencesQuery(
        offset=offset,
        limit=limit,
        domain=domain,
        active_only=active_only,
    )
    return use_case.execute(
        offset=query.offset,
        limit=query.limit,
        domain=query.domain,
        active_only=query.active_only,
    )


@router.post("/paths", response_model=LearningPathResponse, status_code=status.HTTP_201_CREATED)
def create_learning_path(
    request: CreateLearningPathRequest,
    use_case: CreateLearningPathUseCase = Depends(get_create_learning_path_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> LearningPathDTO:
    ensure_owner_or_role(
        current_user,
        request.user_id,
        detail="No puedes crear rutas para otro usuario",
    )
    dto = CreateLearningPathDTO(
        user_id=request.user_id,
        title=request.title,
        objective=request.objective,
        competence_ids=request.competence_ids,
    )
    return use_case.execute(dto)


@router.get("/users/{user_id}/paths", response_model=list[LearningPathResponse])
def list_learning_paths_by_user(
    user_id: UUID,
    use_case: ListLearningPathsByUserUseCase = Depends(get_list_learning_paths_by_user_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> Sequence[LearningPathDTO]:
    ensure_owner_or_role(current_user, user_id, detail="No tienes permiso para ver estas rutas")
    return use_case.execute(user_id)


@router.get(
    "/users/{user_id}/diagnostic-summary",
    response_model=LearningDiagnosticSummaryResponse,
)
def get_learning_diagnostic_summary(
    user_id: UUID,
    use_case: GetLearningDiagnosticSummaryUseCase = Depends(get_learning_diagnostic_summary_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> LearningDiagnosticSummaryDTO:
    ensure_owner_or_role(current_user, user_id, detail="No tienes permiso para ver este diagnostico")
    return use_case.execute(user_id)


@router.get(
    "/users/{user_id}/next-step-recommendation",
    response_model=LearningNextStepRecommendationResponse,
)
def get_learning_next_step_recommendation(
    user_id: UUID,
    use_case: GetLearningNextStepRecommendationUseCase = Depends(get_learning_next_step_recommendation_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> LearningNextStepRecommendationDTO:
    ensure_owner_or_role(current_user, user_id, detail="No tienes permiso para ver esta recomendacion")
    return use_case.execute(user_id)


@router.get("/paths/{path_id}/progress", response_model=list[LearningProgressResponse])
def list_learning_progress_by_path(
    path_id: UUID,
    use_case: ListLearningProgressByPathUseCase = Depends(get_list_learning_progress_by_path_use_case),
    _: AuthenticatedUser = Depends(get_current_user),
) -> Sequence[LearningProgressDTO]:
    return use_case.execute(path_id)


@router.get("/paths/{path_id}/details", response_model=LearningPathDetailsResponse)
def get_learning_path_details(
    path_id: UUID,
    use_case: GetLearningPathDetailsUseCase = Depends(get_learning_path_details_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> LearningPathDetailsDTO:
    details = use_case.execute(path_id)
    ensure_owner_or_role(
        current_user,
        details.user_id,
        detail="No tienes permiso para ver este detalle de ruta",
    )
    return details


@router.patch("/progress/{progress_id}", response_model=LearningProgressResponse)
def update_learning_progress(
    progress_id: UUID,
    request: UpdateLearningProgressRequest,
    use_case: UpdateLearningProgressUseCase = Depends(get_update_learning_progress_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> LearningProgressDTO:
    dto = UpdateLearningProgressDTO(
        progress_id=progress_id,
        status=request.status,
        evidence_type=request.evidence_type,
        evidence_summary=request.evidence_summary,
    )
    return use_case.execute(
        dto,
        requester_id=current_user.id,
        is_privileged=current_user.role_code in PRIVILEGED_ROLES,
    )
