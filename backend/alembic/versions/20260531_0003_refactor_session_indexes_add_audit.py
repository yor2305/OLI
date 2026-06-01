"""refactor session indexes, add audit log table

Revision ID: 20260531_0003
Revises: 20260531_0002
Create Date: 2026-05-31
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision = "20260531_0003"
down_revision = "20260531_0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.drop_index("ix_his_identity_session_user_id", table_name="HIS_IDENTITY_SESSION")
    op.drop_index("ix_his_identity_session_is_active", table_name="HIS_IDENTITY_SESSION")
    op.create_index(
        "ix_his_identity_session_user_active",
        "HIS_IDENTITY_SESSION",
        ["user_id", "is_active"],
    )
    op.create_table(
        "AUD_IDENTITY_USER_LOG",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("action", sa.String(length=50), nullable=False),
        sa.Column("previous_values", postgresql.JSONB(), nullable=True),
        sa.Column("new_values", postgresql.JSONB(), nullable=True),
        sa.Column("performed_by", sa.UUID(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.ForeignKeyConstraint(
            ["performed_by"],
            ["LIN_IDENTITY_USER.id"],
            name="fk_aud_identity_user_log_performed_by_lin_identity_user",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["LIN_IDENTITY_USER.id"],
            name="fk_aud_identity_user_log_user_id_lin_identity_user",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_aud_identity_user_log"),
    )
    op.create_index("ix_aud_identity_user_log_user_id", "AUD_IDENTITY_USER_LOG", ["user_id"])
    op.create_index("ix_aud_identity_user_log_action", "AUD_IDENTITY_USER_LOG", ["action"])
    op.create_index("ix_aud_identity_user_log_created_at", "AUD_IDENTITY_USER_LOG", ["created_at"])


def downgrade() -> None:
    op.drop_index("ix_aud_identity_user_log_created_at", table_name="AUD_IDENTITY_USER_LOG")
    op.drop_index("ix_aud_identity_user_log_action", table_name="AUD_IDENTITY_USER_LOG")
    op.drop_index("ix_aud_identity_user_log_user_id", table_name="AUD_IDENTITY_USER_LOG")
    op.drop_table("AUD_IDENTITY_USER_LOG")
    op.drop_index("ix_his_identity_session_user_active", table_name="HIS_IDENTITY_SESSION")
    op.create_index("ix_his_identity_session_is_active", "HIS_IDENTITY_SESSION", ["is_active"])
    op.create_index("ix_his_identity_session_user_id", "HIS_IDENTITY_SESSION", ["user_id"])
