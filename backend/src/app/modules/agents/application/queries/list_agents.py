from app.modules.agents.application.dto.agent_dto import AgentDTO
from app.modules.agents.domain.repositories import AgentRepository


class ListAgentsUseCase:
    def __init__(self, agent_repository: AgentRepository) -> None:
        self._agent_repository = agent_repository

    def execute(self) -> list[AgentDTO]:
        agents = self._agent_repository.list_active()
        return [AgentDTO.from_entity(a) for a in agents]
