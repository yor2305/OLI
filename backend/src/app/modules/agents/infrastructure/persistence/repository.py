from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.agents.domain.entities import (
    Agent,
    AgentSpecialization,
    AgentSpecializationCode,
    AgentStatus,
)
from app.modules.agents.domain.repositories import AgentRepository
from app.modules.agents.infrastructure.persistence.models import AgentModel


class SqlAlchemyAgentRepository(AgentRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_active(self) -> list[Agent]:
        models = self._session.scalars(
            select(AgentModel)
            .where(AgentModel.status == AgentStatus.ACTIVE.value)
            .order_by(AgentModel.name.asc())
        ).all()
        return [self._to_entity(model) for model in models]

    def find_by_id(self, agent_id: UUID) -> Agent | None:
        model = self._session.get(AgentModel, agent_id)
        return self._to_entity(model) if model else None

    @staticmethod
    def _to_entity(model: AgentModel) -> Agent:
        return Agent(
            id=model.id,
            name=model.name,
            specialization_code=AgentSpecializationCode(model.specialization_code),
            description=model.description,
            status=AgentStatus(model.status),
            icon=model.icon,
            accent_color=model.accent_color,
            created_at=model.created_at,
        )
