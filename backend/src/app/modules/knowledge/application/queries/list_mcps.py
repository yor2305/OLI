from app.modules.knowledge.application.dto.mcp_dto import MCPDTO
from app.modules.knowledge.domain.repositories import MCPRepository


class ListMCPsUseCase:
    def __init__(self, mcp_repository: MCPRepository) -> None:
        self._mcp_repository = mcp_repository

    def execute(self) -> list[MCPDTO]:
        mcps = self._mcp_repository.list_active()
        return [MCPDTO.from_entity(m) for m in mcps]
