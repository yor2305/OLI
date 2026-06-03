from datetime import datetime, timezone
from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app
from app.modules.knowledge.application.dto.mcp_dto import MCPDTO
from app.modules.knowledge.application.queries.list_agent_mcps import ListAgentMCPsUseCase
from app.modules.knowledge.application.queries.list_mcps import ListMCPsUseCase
from app.modules.knowledge.domain.entities import MCPStatus
from app.modules.knowledge.presentation.routes import (
    get_list_agent_mcps_use_case,
    get_list_mcps_use_case,
)
from tests.helpers import override_auth_student, VALID_SESSION_HEADER


_BASE_TIME = datetime(2026, 6, 1, tzinfo=timezone.utc)

_MCP_1_ID = UUID("d0000000-0000-0000-0000-000000000001")
_MCP_2_ID = UUID("d0000000-0000-0000-0000-000000000002")
_AGENT_1_ID = UUID("c0000000-0000-0000-0000-000000000001")

_FAKE_MCPS = [
    MCPDTO(
        id=_MCP_1_ID,
        name="Context7",
        description="Documentación actualizada.",
        version="1.0",
        url="https://context7.com",
        status=MCPStatus.ACTIVE,
        created_at=_BASE_TIME,
    ),
    MCPDTO(
        id=_MCP_2_ID,
        name="FastAPI",
        description="Documentación de FastAPI.",
        version="1.0",
        url="https://fastapi.tiangolo.com",
        status=MCPStatus.ACTIVE,
        created_at=_BASE_TIME,
    ),
]

_AGENT_MCPS = [_FAKE_MCPS[0]]


class FakeListMCPsUseCase:
    def execute(self) -> list[MCPDTO]:
        return _FAKE_MCPS


class FakeListAgentMCPsUseCase:
    def execute(self, agent_id: UUID) -> list[MCPDTO]:
        if agent_id == _AGENT_1_ID:
            return _AGENT_MCPS
        return []


def test_list_mcps_endpoint_returns_mcps() -> None:
    app.dependency_overrides[get_list_mcps_use_case] = FakeListMCPsUseCase
    app.dependency_overrides[get_list_agent_mcps_use_case] = FakeListAgentMCPsUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get("/api/v1/knowledge/mcps", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["name"] == "Context7"


def test_list_mcps_endpoint_requires_auth() -> None:
    app.dependency_overrides[get_list_mcps_use_case] = FakeListMCPsUseCase
    client = TestClient(app)

    response = client.get("/api/v1/knowledge/mcps")

    app.dependency_overrides.clear()
    assert response.status_code == 401


def test_list_agent_mcps_endpoint_returns_agent_mcps() -> None:
    app.dependency_overrides[get_list_mcps_use_case] = FakeListMCPsUseCase
    app.dependency_overrides[get_list_agent_mcps_use_case] = FakeListAgentMCPsUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get(f"/api/v1/knowledge/agents/{_AGENT_1_ID}/mcps", headers=VALID_SESSION_HEADER)

    app.dependency_overrides.clear()
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Context7"


def test_list_agent_mcps_endpoint_returns_empty_for_unknown_agent() -> None:
    app.dependency_overrides[get_list_mcps_use_case] = FakeListMCPsUseCase
    app.dependency_overrides[get_list_agent_mcps_use_case] = FakeListAgentMCPsUseCase
    override_auth_student()
    client = TestClient(app)

    response = client.get(
        "/api/v1/knowledge/agents/00000000-0000-0000-0000-000000000000/mcps",
        headers=VALID_SESSION_HEADER,
    )

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json() == []
