"""Seed initial data on first startup using the app's own DB session."""

import uuid

from app.modules.agents.infrastructure.persistence.models import AgentModel, AgentSpecializationModel
from app.modules.knowledge.infrastructure.persistence.models import AgentMCPModel, MCPModel
from app.modules.identity.infrastructure.persistence.models import RoleModel, UserModel
from app.modules.learning.infrastructure.persistence.models import CompetenceModel
from app.shared.security import pwd_context


def seed(session):
    role_student = RoleModel(
        id=uuid.UUID("00000000-0000-0000-0000-000000000001"),
        code="STUDENT",
        name="Estudiante",
        description="Rol base para estudiantes",
    )
    role_teacher = RoleModel(
        id=uuid.UUID("00000000-0000-0000-0000-000000000002"),
        code="TEACHER",
        name="Profesor",
        description="Rol base para docentes",
    )
    role_admin = RoleModel(
        id=uuid.UUID("00000000-0000-0000-0000-000000000003"),
        code="ADMIN",
        name="Administrador",
        description="Rol base para administradores",
    )
    for r in (role_student, role_teacher, role_admin):
        existing = session.get(RoleModel, r.id)
        if not existing:
            session.add(r)

    users = [
        UserModel(
            id=uuid.UUID("a0000000-0000-0000-0000-000000000001"),
            full_name="Admin OLI",
            email="admin@oli.com",
            password_hash=pwd_context.hash("admin123"),
            status="ACTIVE",
            role_id=role_admin.id,
        ),
        UserModel(
            id=uuid.UUID("a0000000-0000-0000-0000-000000000002"),
            full_name="Estudiante Demo",
            email="student@oli.com",
            password_hash=pwd_context.hash("student123"),
            status="ACTIVE",
            role_id=role_student.id,
        ),
        UserModel(
            id=uuid.UUID("a0000000-0000-0000-0000-000000000003"),
            full_name="Profesor Demo",
            email="teacher@oli.com",
            password_hash=pwd_context.hash("teacher123"),
            status="ACTIVE",
            role_id=role_teacher.id,
        ),
    ]
    for u in users:
        existing = session.get(UserModel, u.id)
        if not existing:
            session.add(u)

    competences = [
        CompetenceModel(
            id=uuid.UUID("b0000000-0000-0000-0000-000000000001"),
            code="VAR_INTRO",
            name="Introducción a Variables",
            description="Comprender qué son las variables",
            domain="PROGRAMMING",
            level="BASIC",
            is_active=True,
        ),
        CompetenceModel(
            id=uuid.UUID("b0000000-0000-0000-0000-000000000002"),
            code="COND_BASIC",
            name="Condicionales Básicos",
            description="Uso de if/else",
            domain="PROGRAMMING",
            level="BASIC",
            is_active=True,
        ),
        CompetenceModel(
            id=uuid.UUID("b0000000-0000-0000-0000-000000000003"),
            code="LOOPS_BASIC",
            name="Ciclos y Bucles",
            description="Uso de for y while",
            domain="PROGRAMMING",
            level="BASIC",
            is_active=True,
        ),
        CompetenceModel(
            id=uuid.UUID("b0000000-0000-0000-0000-000000000004"),
            code="SQLI_BASIC",
            name="SQL Injection Fundamentals",
            description="Identificar SQL Injection",
            domain="CYBERSECURITY",
            level="BASIC",
            is_active=True,
        ),
        CompetenceModel(
            id=uuid.UUID("b0000000-0000-0000-0000-000000000005"),
            code="DOCKER_INTRO",
            name="Introducción a Docker",
            description="Conceptos básicos de Docker",
            domain="CLOUD",
            level="BASIC",
            is_active=True,
        ),
    ]
    for c in competences:
        existing = session.get(CompetenceModel, c.id)
        if not existing:
            session.add(c)

    agent_specializations = [
        AgentSpecializationModel(
            code="PROGRAMMING",
            name="Programación",
            description="Algoritmos, lógica computacional y lenguajes de programación.",
        ),
        AgentSpecializationModel(
            code="CYBERSECURITY",
            name="Ciberseguridad",
            description="Fundamentos de seguridad, OWASP y desarrollo seguro.",
        ),
        AgentSpecializationModel(
            code="CLOUD",
            name="Cloud Computing",
            description="Infraestructura moderna, Docker, Kubernetes y nube.",
        ),
    ]
    for s in agent_specializations:
        existing = session.get(AgentSpecializationModel, s.code)
        if not existing:
            session.add(s)

    agents = [
        AgentModel(
            id=uuid.UUID("c0000000-0000-0000-0000-000000000001"),
            name="Agente Programación",
            specialization_code="PROGRAMMING",
            description="Agente especializado en algoritmos, lógica computacional y programación.",
            status="ACTIVE",
            icon="Code",
            accent_color="#6366f1",
        ),
        AgentModel(
            id=uuid.UUID("c0000000-0000-0000-0000-000000000002"),
            name="Agente Ciberseguridad",
            specialization_code="CYBERSECURITY",
            description="Agente especializado en OWASP, SQL Injection y desarrollo seguro.",
            status="ACTIVE",
            icon="Shield",
            accent_color="#ef4444",
        ),
        AgentModel(
            id=uuid.UUID("c0000000-0000-0000-0000-000000000003"),
            name="Agente Cloud",
            specialization_code="CLOUD",
            description="Agente especializado en Docker, Kubernetes y computación en la nube.",
            status="ACTIVE",
            icon="Cloud",
            accent_color="#3b82f6",
        ),
    ]
    for a in agents:
        existing = session.get(AgentModel, a.id)
        if not existing:
            session.add(a)

    session.flush()

    mcps = [
        MCPModel(
            id=uuid.UUID("d0000000-0000-0000-0000-000000000001"),
            name="Context7",
            description="Documentación actualizada de librerías y frameworks.",
            version="1.0",
            url="https://context7.com",
            status="ACTIVE",
        ),
        MCPModel(
            id=uuid.UUID("d0000000-0000-0000-0000-000000000002"),
            name="FastAPI",
            description="Documentación oficial de FastAPI para backend.",
            version="1.0",
            url="https://fastapi.tiangolo.com",
            status="ACTIVE",
        ),
        MCPModel(
            id=uuid.UUID("d0000000-0000-0000-0000-000000000003"),
            name="OWASP",
            description="Guía OWASP Top 10 y desarrollo seguro.",
            version="1.0",
            url="https://owasp.org",
            status="ACTIVE",
        ),
        MCPModel(
            id=uuid.UUID("d0000000-0000-0000-0000-000000000004"),
            name="Docker",
            description="Documentación oficial de Docker y contenedores.",
            version="1.0",
            url="https://docs.docker.com",
            status="ACTIVE",
        ),
        MCPModel(
            id=uuid.UUID("d0000000-0000-0000-0000-000000000005"),
            name="Python",
            description="Documentación oficial de Python y mejores prácticas.",
            version="1.0",
            url="https://docs.python.org",
            status="ACTIVE",
        ),
    ]
    for m in mcps:
        existing = session.get(MCPModel, m.id)
        if not existing:
            session.add(m)

    session.flush()

    agent_prog_id = uuid.UUID("c0000000-0000-0000-0000-000000000001")
    agent_sec_id = uuid.UUID("c0000000-0000-0000-0000-000000000002")
    agent_cloud_id = uuid.UUID("c0000000-0000-0000-0000-000000000003")

    agent_mcp_links = [
        AgentMCPModel(agent_id=agent_prog_id, mcp_id=uuid.UUID("d0000000-0000-0000-0000-000000000001")),
        AgentMCPModel(agent_id=agent_prog_id, mcp_id=uuid.UUID("d0000000-0000-0000-0000-000000000002")),
        AgentMCPModel(agent_id=agent_prog_id, mcp_id=uuid.UUID("d0000000-0000-0000-0000-000000000005")),
        AgentMCPModel(agent_id=agent_sec_id, mcp_id=uuid.UUID("d0000000-0000-0000-0000-000000000001")),
        AgentMCPModel(agent_id=agent_sec_id, mcp_id=uuid.UUID("d0000000-0000-0000-0000-000000000003")),
        AgentMCPModel(agent_id=agent_cloud_id, mcp_id=uuid.UUID("d0000000-0000-0000-0000-000000000001")),
        AgentMCPModel(agent_id=agent_cloud_id, mcp_id=uuid.UUID("d0000000-0000-0000-0000-000000000004")),
    ]
    for link in agent_mcp_links:
        existing = session.get(AgentMCPModel, (link.agent_id, link.mcp_id))
        if not existing:
            session.add(link)
