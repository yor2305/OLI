from uuid import UUID

from app.modules.agents.application.dto.agent_dto import AgentDTO
from app.modules.agents.application.errors import AgentNotFoundByUserError
from app.modules.agents.domain.repositories import AgentRepository


class GetAgentByIdUseCase:
    def __init__(self, agent_repository: AgentRepository) -> None:
        self._agent_repository = agent_repository

    def execute(self, agent_id: UUID) -> AgentDTO:
        agent = self._agent_repository.find_by_id(agent_id)
        if agent is None:
            raise AgentNotFoundByUserError(f"Agente no encontrado: {agent_id}")
        return AgentDTO.from_entity(agent)
