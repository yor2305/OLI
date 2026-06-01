from collections.abc import Sequence

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.modules.learning.application.commands.create_competence import CreateCompetenceUseCase
from app.modules.learning.application.dto.competence_dto import (
    CompetenceDTO,
    CreateCompetenceDTO,
)
from app.modules.learning.application.errors import CompetenceCodeAlreadyExistsError
from app.modules.learning.application.queries.list_competences import ListCompetencesUseCase
from app.modules.learning.infrastructure.persistence.repositories import (
    SqlAlchemyCompetenceRepository,
)
from app.modules.learning.presentation.schemas import (
    CompetenceResponse,
    CreateCompetenceRequest,
    ListCompetencesQuery,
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


@router.post(
    "/competences",
    response_model=CompetenceResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_competence(
    request: CreateCompetenceRequest,
    use_case: CreateCompetenceUseCase = Depends(get_create_competence_use_case),
) -> CompetenceDTO:
    dto = CreateCompetenceDTO(
        code=request.code,
        name=request.name,
        description=request.description,
        domain=request.domain,
        level=request.level,
    )
    try:
        return use_case.execute(dto)
    except CompetenceCodeAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))


@router.get("/competences", response_model=list[CompetenceResponse])
def list_competences(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    domain: str | None = Query(default=None, min_length=3, max_length=80),
    active_only: bool = Query(default=True),
    use_case: ListCompetencesUseCase = Depends(get_list_competences_use_case),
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
