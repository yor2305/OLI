CREATE TABLE IF NOT EXISTS "AUD_IDENTITY_USER_LOG" (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    action VARCHAR(50) NOT NULL,
    previous_values JSONB,
    new_values JSONB,
    performed_by UUID,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_aud_identity_user_log_user_id_lin_identity_user FOREIGN KEY (user_id) REFERENCES "LIN_IDENTITY_USER" (id),
    CONSTRAINT fk_aud_identity_user_log_performed_by_lin_identity_user FOREIGN KEY (performed_by) REFERENCES "LIN_IDENTITY_USER" (id)
);

CREATE INDEX IF NOT EXISTS ix_aud_identity_user_log_user_id ON "AUD_IDENTITY_USER_LOG" (user_id);
CREATE INDEX IF NOT EXISTS ix_aud_identity_user_log_action ON "AUD_IDENTITY_USER_LOG" (action);
CREATE INDEX IF NOT EXISTS ix_aud_identity_user_log_created_at ON "AUD_IDENTITY_USER_LOG" (created_at);
