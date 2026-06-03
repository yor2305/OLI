from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.knowledge.domain.entities import MCP, MCPStatus
from app.modules.knowledge.domain.repositories import MCPRepository
from app.modules.knowledge.infrastructure.persistence.models import AgentMCPModel, MCPModel


class SqlAlchemyMCPRepository(MCPRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_active(self) -> list[MCP]:
        models = self._session.scalars(
            select(MCPModel)
            .where(MCPModel.status == MCPStatus.ACTIVE.value)
            .order_by(MCPModel.name.asc())
        ).all()
        return [self._to_entity(model) for model in models]

    def find_by_id(self, mcp_id: UUID) -> MCP | None:
        model = self._session.get(MCPModel, mcp_id)
        return self._to_entity(model) if model else None

    def list_by_agent(self, agent_id: UUID) -> list[MCP]:
        models = self._session.scalars(
            select(MCPModel)
            .join(AgentMCPModel, AgentMCPModel.mcp_id == MCPModel.id)
            .where(AgentMCPModel.agent_id == agent_id)
            .order_by(MCPModel.name.asc())
        ).all()
        return [self._to_entity(model) for model in models]

    @staticmethod
    def _to_entity(model: MCPModel) -> MCP:
        return MCP(
            id=model.id,
            name=model.name,
            description=model.description,
            version=model.version,
            url=model.url,
            status=MCPStatus(model.status),
            created_at=model.created_at,
        )
