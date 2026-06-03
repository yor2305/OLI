CREATE TABLE IF NOT EXISTS "LIN_LEARNING_PATH" (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    title VARCHAR(150) NOT NULL,
    objective VARCHAR(500) NOT NULL,
    status VARCHAR(30) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ck_lin_learning_path_status CHECK (status IN ('ACTIVE', 'COMPLETED', 'PAUSED')),
    CONSTRAINT fk_lin_learning_path_user_id_lin_identity_user FOREIGN KEY (user_id) REFERENCES "LIN_IDENTITY_USER" (id)
);

CREATE INDEX IF NOT EXISTS ix_lin_learning_path_user_id ON "LIN_LEARNING_PATH" (user_id);
CREATE INDEX IF NOT EXISTS ix_lin_learning_path_status ON "LIN_LEARNING_PATH" (status);

CREATE TABLE IF NOT EXISTS "LIN_LEARNING_PATH_COMPETENCE" (
    id UUID PRIMARY KEY,
    path_id UUID NOT NULL,
    competence_id UUID NOT NULL,
    sequence_order INTEGER NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_lin_learning_path_competence_path_id_lin_learning_path FOREIGN KEY (path_id) REFERENCES "LIN_LEARNING_PATH" (id),
    CONSTRAINT fk_lpc_competence_id_ref_learning_competence FOREIGN KEY (competence_id) REFERENCES "REF_LEARNING_COMPETENCE" (id),
    CONSTRAINT uq_lin_learning_path_competence_path_competence UNIQUE (path_id, competence_id),
    CONSTRAINT uq_lin_learning_path_competence_path_order UNIQUE (path_id, sequence_order)
);

CREATE INDEX IF NOT EXISTS ix_lin_learning_path_competence_path_id ON "LIN_LEARNING_PATH_COMPETENCE" (path_id);
CREATE INDEX IF NOT EXISTS ix_lin_learning_path_competence_competence_id ON "LIN_LEARNING_PATH_COMPETENCE" (competence_id);

CREATE TABLE IF NOT EXISTS "LIN_LEARNING_PROGRESS" (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    path_id UUID NOT NULL,
    competence_id UUID NOT NULL,
    status VARCHAR(30) NOT NULL,
    evidence_count INTEGER NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ck_lin_learning_progress_status CHECK (status IN ('NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED')),
    CONSTRAINT fk_lin_learning_progress_user_id_lin_identity_user FOREIGN KEY (user_id) REFERENCES "LIN_IDENTITY_USER" (id),
    CONSTRAINT fk_lin_learning_progress_path_id_lin_learning_path FOREIGN KEY (path_id) REFERENCES "LIN_LEARNING_PATH" (id),
    CONSTRAINT fk_lp_competence_id_ref_learning_competence FOREIGN KEY (competence_id) REFERENCES "REF_LEARNING_COMPETENCE" (id),
    CONSTRAINT uq_lin_learning_progress_path_competence UNIQUE (path_id, competence_id)
);

CREATE INDEX IF NOT EXISTS ix_lin_learning_progress_user_id ON "LIN_LEARNING_PROGRESS" (user_id);
CREATE INDEX IF NOT EXISTS ix_lin_learning_progress_path_id ON "LIN_LEARNING_PROGRESS" (path_id);
CREATE INDEX IF NOT EXISTS ix_lin_learning_progress_competence_id ON "LIN_LEARNING_PROGRESS" (competence_id);
CREATE INDEX IF NOT EXISTS ix_lin_learning_progress_status ON "LIN_LEARNING_PROGRESS" (status);
