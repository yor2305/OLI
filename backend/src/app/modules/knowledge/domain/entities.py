from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from uuid import UUID, uuid4


class MCPStatus(StrEnum):
    ACTIVE = "ACTIVE"
    DEPRECATED = "DEPRECATED"


@dataclass(frozen=True)
class MCP:
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    description: str = ""
    version: str = "1.0"
    url: str = ""
    status: MCPStatus = MCPStatus.ACTIVE
    created_at: datetime | None = None


@dataclass(frozen=True)
class AgentMCP:
    agent_id: UUID
    mcp_id: UUID
