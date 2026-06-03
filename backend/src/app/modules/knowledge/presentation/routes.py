from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.modules.knowledge.application.dto.mcp_dto import MCPDTO
from app.modules.knowledge.application.queries.list_agent_mcps import ListAgentMCPsUseCase
from app.modules.knowledge.application.queries.list_mcps import ListMCPsUseCase
from app.modules.knowledge.infrastructure.persistence.repository import SqlAlchemyMCPRepository
from app.modules.knowledge.presentation.schemas import MCPResponse
from app.shared.authorization import AuthenticatedUser, get_current_user
from app.shared.db.session import get_db_session

router = APIRouter(prefix="/knowledge", tags=["knowledge"])


def get_list_mcps_use_case(
    session: Session = Depends(get_db_session),
) -> ListMCPsUseCase:
    return ListMCPsUseCase(SqlAlchemyMCPRepository(session))


def get_list_agent_mcps_use_case(
    session: Session = Depends(get_db_session),
) -> ListAgentMCPsUseCase:
    return ListAgentMCPsUseCase(SqlAlchemyMCPRepository(session))


@router.get("/mcps", response_model=list[MCPResponse])
def list_mcps(
    use_case: ListMCPsUseCase = Depends(get_list_mcps_use_case),
    _: AuthenticatedUser = Depends(get_current_user),
) -> list[MCPDTO]:
    return use_case.execute()


@router.get("/agents/{agent_id}/mcps", response_model=list[MCPResponse])
def list_agent_mcps(
    agent_id: UUID,
    use_case: ListAgentMCPsUseCase = Depends(get_list_agent_mcps_use_case),
    _: AuthenticatedUser = Depends(get_current_user),
) -> list[MCPDTO]:
    return use_case.execute(agent_id)
