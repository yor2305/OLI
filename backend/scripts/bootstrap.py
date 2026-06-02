"""Seed initial data for local development."""

import uuid
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.shared.security import pwd_context

ROLE_ID_STUDENT = uuid.UUID("00000000-0000-0000-0000-000000000001")
ROLE_ID_TEACHER = uuid.UUID("00000000-0000-0000-0000-000000000002")
ROLE_ID_ADMIN = uuid.UUID("00000000-0000-0000-0000-000000000003")

SEED_USERS = [
    {
        "id": uuid.UUID("a0000000-0000-0000-0000-000000000001"),
        "full_name": "Admin OLI",
        "email": "admin@oli.com",
        "password": "admin123",
        "role_id": ROLE_ID_ADMIN,
    },
    {
        "id": uuid.UUID("a0000000-0000-0000-0000-000000000002"),
        "full_name": "Estudiante Demo",
        "email": "student@oli.com",
        "password": "student123",
        "role_id": ROLE_ID_STUDENT,
    },
    {
        "id": uuid.UUID("a0000000-0000-0000-0000-000000000003"),
        "full_name": "Profesor Demo",
        "email": "teacher@oli.com",
        "password": "teacher123",
        "role_id": ROLE_ID_TEACHER,
    },
]

SEED_COMPETENCES = [
    {
        "id": uuid.UUID("b0000000-0000-0000-0000-000000000001"),
        "code": "VAR_INTRO",
        "name": "Introducción a Variables",
        "description": "Comprender qué son las variables y cómo se usan en programación",
        "domain": "PROGRAMMING",
        "level": 1,
    },
    {
        "id": uuid.UUID("b0000000-0000-0000-0000-000000000002"),
        "code": "COND_BASIC",
        "name": "Condicionales Básicos",
        "description": "Uso de if/else para tomar decisiones en código",
        "domain": "PROGRAMMING",
        "level": 2,
    },
    {
        "id": uuid.UUID("b0000000-0000-0000-0000-000000000003"),
        "code": "LOOPS_BASIC",
        "name": "Ciclos y Bucles",
        "description": "Uso de for y while para iterar",
        "domain": "PROGRAMMING",
        "level": 2,
    },
    {
        "id": uuid.UUID("b0000000-0000-0000-0000-000000000004"),
        "code": "SQLI_BASIC",
        "name": "SQL Injection Fundamentals",
        "description": "Identificar y prevenir SQL Injection",
        "domain": "CYBERSECURITY",
        "level": 1,
    },
    {
        "id": uuid.UUID("b0000000-0000-0000-0000-000000000005"),
        "code": "DOCKER_INTRO",
        "name": "Introducción a Docker",
        "description": "Conceptos básicos de contenedores y Docker",
        "domain": "CLOUD",
        "level": 1,
    },
]


def seed_roles(session: Session):
    roles = [
        {"id": ROLE_ID_STUDENT, "code": "STUDENT", "name": "Estudiante", "description": "Rol base para estudiantes"},
        {"id": ROLE_ID_TEACHER, "code": "TEACHER", "name": "Profesor", "description": "Rol base para docentes"},
        {"id": ROLE_ID_ADMIN, "code": "ADMIN", "name": "Administrador", "description": "Rol base para administradores"},
    ]
    for r in roles:
        session.execute(
            text("""
                INSERT INTO REF_IDENTITY_ROLE (id, code, name, description)
                VALUES (:id, :code, :name, :description)
                ON CONFLICT (code) DO NOTHING
            """),
            r,
        )
    print("  Roles seeded")


def seed_users(session: Session):
    for u in SEED_USERS:
        pw_hash = pwd_context.hash(u["password"])
        session.execute(
            text("""
                INSERT INTO LIN_IDENTITY_USER (id, full_name, email, password_hash, status, role_id)
                VALUES (:id, :full_name, :email, :password_hash, 'ACTIVE', :role_id)
                ON CONFLICT (email) DO UPDATE SET
                    full_name = EXCLUDED.full_name,
                    password_hash = EXCLUDED.password_hash
            """),
            {"id": u["id"], "full_name": u["full_name"], "email": u["email"],
             "password_hash": pw_hash, "role_id": u["role_id"]},
        )
    print("  Users seeded")


def seed_competences(session: Session):
    for c in SEED_COMPETENCES:
        session.execute(
            text("""
                INSERT INTO REF_LEARNING_COMPETENCE (id, code, name, description, domain, level, is_active)
                VALUES (:id, :code, :name, :description, :domain, :level, true)
                ON CONFLICT (code) DO UPDATE SET
                    name = EXCLUDED.name,
                    description = EXCLUDED.description
            """),
            c,
        )
    print("  Competences seeded")


def main():
    engine = create_engine(settings.database_url)
    with Session(engine) as session:
        print("Bootstrapping OLI seed data...")
        seed_roles(session)
        session.commit()
        seed_users(session)
        session.commit()
        seed_competences(session)
        session.commit()
    print("Done.")


if __name__ == "__main__":
    main()
