from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from app.modules.knowledge.domain.entities import MCP, MCPStatus


@dataclass(frozen=True)
class MCPDTO:
    id: UUID
    name: str
    description: str
    version: str
    url: str
    status: MCPStatus
    created_at: datetime

    @classmethod
    def from_entity(cls, mcp: MCP) -> "MCPDTO":
        return cls(
            id=mcp.id,
            name=mcp.name,
            description=mcp.description,
            version=mcp.version,
            url=mcp.url,
            status=mcp.status,
            created_at=mcp.created_at,
        )
