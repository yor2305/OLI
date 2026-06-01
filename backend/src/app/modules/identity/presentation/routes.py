from collections.abc import Sequence

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.modules.identity.application.dto.role_dto import RoleDTO
from app.modules.identity.application.queries.list_roles import ListRolesUseCase
from app.modules.identity.infrastructure.persistence.repositories import SqlAlchemyRoleRepository
from app.modules.identity.presentation.schemas import RoleResponse
from app.shared.db.session import get_db_session

router = APIRouter(prefix="/identity", tags=["identity"])


def get_role_catalog_use_case(session: Session = Depends(get_db_session)) -> ListRolesUseCase:
    repository = SqlAlchemyRoleRepository(session)
    return ListRolesUseCase(repository)


@router.get("/roles", response_model=list[RoleResponse])
def list_roles(use_case: ListRolesUseCase = Depends(get_role_catalog_use_case)) -> Sequence[RoleDTO]:
    return use_case.execute()
