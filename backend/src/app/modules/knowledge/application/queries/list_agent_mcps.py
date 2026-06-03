from uuid import UUID

from app.modules.knowledge.application.dto.mcp_dto import MCPDTO
from app.modules.knowledge.domain.repositories import MCPRepository


class ListAgentMCPsUseCase:
    def __init__(self, mcp_repository: MCPRepository) -> None:
        self._mcp_repository = mcp_repository

    def execute(self, agent_id: UUID) -> list[MCPDTO]:
        mcps = self._mcp_repository.list_by_agent(agent_id)
        return [MCPDTO.from_entity(m) for m in mcps]
