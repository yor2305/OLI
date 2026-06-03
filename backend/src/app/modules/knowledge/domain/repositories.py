from typing import Protocol
from uuid import UUID

from app.modules.knowledge.domain.entities import MCP


class MCPRepository(Protocol):
    def list_active(self) -> list[MCP]: ...
    def find_by_id(self, mcp_id: UUID) -> MCP | None: ...
    def list_by_agent(self, agent_id: UUID) -> list[MCP]: ...
