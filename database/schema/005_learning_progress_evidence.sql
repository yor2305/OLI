CREATE TABLE IF NOT EXISTS "HIS_LEARNING_PROGRESS_EVIDENCE" (
    id UUID PRIMARY KEY,
    progress_id UUID NOT NULL,
    previous_status VARCHAR(30) NOT NULL,
    new_status VARCHAR(30) NOT NULL,
    evidence_type VARCHAR(40) NOT NULL,
    evidence_summary VARCHAR(500) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ck_his_learning_progress_evidence_previous_status CHECK (previous_status IN ('NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED')),
    CONSTRAINT ck_his_learning_progress_evidence_new_status CHECK (new_status IN ('NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED')),
    CONSTRAINT fk_his_learning_progress_evidence_progress_id_lin_learning_progress FOREIGN KEY (progress_id) REFERENCES "LIN_LEARNING_PROGRESS" (id)
);

CREATE INDEX IF NOT EXISTS ix_his_learning_progress_evidence_progress_id ON "HIS_LEARNING_PROGRESS_EVIDENCE" (progress_id);
CREATE INDEX IF NOT EXISTS ix_his_learning_progress_evidence_created_at ON "HIS_LEARNING_PROGRESS_EVIDENCE" (created_at);
