CREATE TABLE IF NOT EXISTS "REF_IDENTITY_ROLE" (
    id UUID PRIMARY KEY,
    code VARCHAR(30) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(255),
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS "LIN_IDENTITY_USER" (
    id UUID PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    status VARCHAR(30) NOT NULL,
    role_id UUID NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ck_lin_identity_user_status CHECK (status IN ('ACTIVE', 'INACTIVE', 'BLOCKED')),
    CONSTRAINT fk_lin_identity_user_role FOREIGN KEY (role_id) REFERENCES "REF_IDENTITY_ROLE" (id)
);

CREATE INDEX IF NOT EXISTS idx_lin_identity_user_role_id ON "LIN_IDENTITY_USER" (role_id);
CREATE INDEX IF NOT EXISTS idx_lin_identity_user_status ON "LIN_IDENTITY_USER" (status);

CREATE TABLE IF NOT EXISTS "HIS_IDENTITY_SESSION" (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    started_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ended_at TIMESTAMPTZ,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    CONSTRAINT ck_his_identity_session_ended_after_started CHECK (ended_at IS NULL OR ended_at >= started_at),
    CONSTRAINT fk_his_identity_session_user FOREIGN KEY (user_id) REFERENCES "LIN_IDENTITY_USER" (id)
);

CREATE INDEX IF NOT EXISTS idx_his_identity_session_user_id ON "HIS_IDENTITY_SESSION" (user_id);
CREATE INDEX IF NOT EXISTS idx_his_identity_session_is_active ON "HIS_IDENTITY_SESSION" (is_active);
