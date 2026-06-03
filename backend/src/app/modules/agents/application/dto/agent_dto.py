from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID

from app.modules.agents.domain.entities import Agent, AgentSpecializationCode, AgentStatus
from app.modules.agents.domain.repositories import AgentRepository


@dataclass(frozen=True)
class AgentDTO:
    id: UUID
    name: str
    specialization_code: AgentSpecializationCode
    description: str
    status: AgentStatus
    icon: str
    accent_color: str
    created_at: datetime

    @classmethod
    def from_entity(cls, agent: Agent) -> "AgentDTO":
        return cls(
            id=agent.id,
            name=agent.name,
            specialization_code=agent.specialization_code,
            description=agent.description,
            status=agent.status,
            icon=agent.icon,
            accent_color=agent.accent_color,
            created_at=agent.created_at,
        )
