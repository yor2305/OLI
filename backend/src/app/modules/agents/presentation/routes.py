from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.modules.agents.application.dto.agent_dto import AgentDTO
from app.modules.agents.application.queries.get_agent_by_id import GetAgentByIdUseCase
from app.modules.agents.application.queries.list_agents import ListAgentsUseCase
from app.modules.agents.infrastructure.persistence.repository import SqlAlchemyAgentRepository
from app.modules.agents.presentation.schemas import AgentResponse
from app.shared.authorization import AuthenticatedUser, get_current_user
from app.shared.db.session import get_db_session

router = APIRouter(prefix="/agents", tags=["agents"])


def get_list_agents_use_case(
    session: Session = Depends(get_db_session),
) -> ListAgentsUseCase:
    return ListAgentsUseCase(SqlAlchemyAgentRepository(session))


def get_agent_by_id_use_case(
    session: Session = Depends(get_db_session),
) -> GetAgentByIdUseCase:
    return GetAgentByIdUseCase(SqlAlchemyAgentRepository(session))


@router.get("", response_model=list[AgentResponse])
def list_agents(
    use_case: ListAgentsUseCase = Depends(get_list_agents_use_case),
    _: AuthenticatedUser = Depends(get_current_user),
) -> list[AgentDTO]:
    return use_case.execute()


@router.get("/{agent_id}", response_model=AgentResponse)
def get_agent_by_id(
    agent_id: UUID,
    use_case: GetAgentByIdUseCase = Depends(get_agent_by_id_use_case),
    _: AuthenticatedUser = Depends(get_current_user),
) -> AgentDTO:
    return use_case.execute(agent_id)
