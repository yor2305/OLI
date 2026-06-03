-- Snapshot documental Agent MVP.
-- Fuente ejecutable: backend/alembic/versions/53697aef2d2c_add_agent_tables.py

CREATE TABLE "REF_AGENT_SPECIALIZATION" (
    code VARCHAR(40) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(500) NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT ck_ref_agent_specialization_code CHECK (code IN ('PROGRAMMING', 'CYBERSECURITY', 'CLOUD')),
    CONSTRAINT uq_ref_agent_specialization_name UNIQUE (name)
);

CREATE TABLE "LIN_AGENT" (
    id UUID PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    specialization_code VARCHAR(40) NOT NULL,
    description VARCHAR(500) NOT NULL,
    status VARCHAR(30) NOT NULL,
    icon VARCHAR(100) NOT NULL,
    accent_color VARCHAR(20) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT ck_lin_agent_status CHECK (status IN ('ACTIVE', 'DRAFT', 'DEPRECATED')),
    CONSTRAINT fk_lin_agent_specialization_code_ref_agent_specialization FOREIGN KEY (specialization_code) REFERENCES "REF_AGENT_SPECIALIZATION"(code),
    CONSTRAINT uq_lin_agent_name UNIQUE (name)
);

CREATE INDEX ix_lin_agent_specialization_code ON "LIN_AGENT" (specialization_code);
CREATE INDEX ix_lin_agent_status ON "LIN_AGENT" (status);
