"""Seed initial data on first startup using the app's own DB session."""

import uuid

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
