"""Repository protocols for Agents bounded context."""
from typing import Protocol
from uuid import UUID

from app.modules.agents.domain.entities import Agent


class AgentRepository(Protocol):
    """Persistence boundary for Agent aggregate."""

    def list_active(self) -> list[Agent]:
        """Return all active agents ordered by name."""

    def find_by_id(self, agent_id: UUID) -> Agent | None:
        """Return agent or None if not found."""
