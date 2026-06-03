from datetime import datetime, timezone
from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app
from app.modules.agents.application.dto.agent_dto import AgentDTO
from app.modules.agents.application.queries.get_agent_by_id import GetAgentByIdUseCase
from app.modules.agents.application.queries.list_agents import ListAgentsUseCase
from app.modules.agents.domain.entities import AgentSpecializationCode, AgentStatus
from app.modules.agents.presentation.routes import (
    get_agent_by_id_use_case,
    get_list_agents_use_case,
)
from tests.helpers import override_auth_student, VALID_SESSION_HEADER


_BASE_TIME = datetime(2026, 6, 1, tzinfo=timezone.utc)

_AGENT_1_ID = UUID("c0000000-0000-0000-0000-000000000001")
_AGENT_2_ID = UUID("c0000000-0000-0000-0000-000000000002")

_FAKE_AGENTS = [
    AgentDTO(
        id=_AGENT_1_ID,
        name="Agente Programación",
        specialization_code=AgentSpecializationCode.PROGRAMMING,
        description="Agente de programación.",
        status=AgentStatus.ACTIVE,
        icon="Code",
        accent_color="#6366f1",
        created_at=_BASE_TIME,
    ),
    AgentDTO(
        id=_AGENT_2_ID,
        name="Agente Ciberseguridad",
        specialization_code=AgentSpecializationCode.CYBERSECURITY,
        description="Agente de ciberseguridad.",
        status=AgentStatus.ACTIVE,
        icon="Shield",
        accent_color="#ef4444",
        created_at=_BASE_TIME,
    ),
]


class FakeListAgentsUseCase:
    def execute(self) -> list[AgentDTO]:
        return _FAKE_AGENTS


class FakeGetAgentByIdUseCase:
    def execute(self, agent_id: UUID) -> AgentDTO:
        for agent in _FAKE_AGENTS:
            if agent.id == agent_id:
                return agent
        from app.modules.agents.application.errors import AgentNotFoundByUserError
        raise AgentNotFoundByUserError(f"Agente no encontrado: {agent_id}")


def test_list_agents_endpoint_returns_agents() -> None:
    app.dependency_overrides[get_list_agents_use_case] = FakeListAgentsUseCase
    app.dependency_overrides[get_agent_by_id_use_case] = FakeGetAgentByIdUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get("/api/v1/agents", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["name"] == "Agente Programación"
    assert data[0]["specialization_code"] == "PROGRAMMING"


def test_list_agents_endpoint_requires_auth() -> None:
    app.dependency_overrides[get_list_agents_use_case] = FakeListAgentsUseCase
    client = TestClient(app)

    response = client.get("/api/v1/agents")

    app.dependency_overrides.clear()
    assert response.status_code == 401


def test_get_agent_by_id_endpoint_returns_agent() -> None:
    app.dependency_overrides[get_list_agents_use_case] = FakeListAgentsUseCase
    app.dependency_overrides[get_agent_by_id_use_case] = FakeGetAgentByIdUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get(f"/api/v1/agents/{_AGENT_1_ID}", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Agente Programación"
    assert data["specialization_code"] == "PROGRAMMING"
    assert data["status"] == "ACTIVE"


def test_get_agent_by_id_endpoint_returns_404_for_unknown() -> None:
    app.dependency_overrides[get_list_agents_use_case] = FakeListAgentsUseCase
    app.dependency_overrides[get_agent_by_id_use_case] = FakeGetAgentByIdUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        "/api/v1/agents/00000000-0000-0000-0000-000000000000",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 404
