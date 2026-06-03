"""Domain entities for Agent bounded context.

Agents son especializaciones del Core Learning Engine (no sistemas independientes).
Cada agente tiene un dominio de conocimiento y puede asociarse a MCPs.
"""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import UUID, uuid4


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class AgentStatus(StrEnum):
    """Estado operativo del agente."""

    ACTIVE = "ACTIVE"
    DRAFT = "DRAFT"
    DEPRECATED = "DEPRECATED"


class AgentSpecializationCode(StrEnum):
    """Catálogo cerrado de especializaciones soportadas en el MVP."""

    PROGRAMMING = "PROGRAMMING"
    CYBERSECURITY = "CYBERSECURITY"
    CLOUD = "CLOUD"


@dataclass(frozen=True)
class AgentSpecialization:
    """Tipo de especialización de un agente (referencia)."""

    code: AgentSpecializationCode
    name: str
    description: str


@dataclass(frozen=True)
class Agent:
    """Agente especializado del Core Learning Engine."""

    name: str
    specialization_code: AgentSpecializationCode
    description: str
    id: UUID = field(default_factory=uuid4)
    status: AgentStatus = AgentStatus.ACTIVE
    icon: str = ""
    accent_color: str = "#6366f1"
    created_at: datetime = field(default_factory=_utcnow)

    def is_active(self) -> bool:
        return self.status == AgentStatus.ACTIVE
