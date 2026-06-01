"""identity bootstrap

Revision ID: 20260531_0001
Revises: None
Create Date: 2026-05-31
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "20260531_0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "REF_IDENTITY_ROLE",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("description", sa.String(length=255), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.PrimaryKeyConstraint("id", name="pk_ref_identity_role"),
        sa.UniqueConstraint("code", name="uq_ref_identity_role_code"),
    )
    op.create_table(
        "LIN_IDENTITY_USER",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("full_name", sa.String(length=150), nullable=False),
        sa.Column("email", sa.String(length=150), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("role_id", sa.UUID(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint("status IN ('ACTIVE', 'INACTIVE', 'BLOCKED')", name="ck_lin_identity_user_status"),
        sa.ForeignKeyConstraint(["role_id"], ["REF_IDENTITY_ROLE.id"], name="fk_lin_identity_user_role_id_ref_identity_role"),
        sa.PrimaryKeyConstraint("id", name="pk_lin_identity_user"),
        sa.UniqueConstraint("email", name="uq_lin_identity_user_email"),
    )
    op.create_index("ix_lin_identity_user_role_id", "LIN_IDENTITY_USER", ["role_id"])
    op.create_index("ix_lin_identity_user_status", "LIN_IDENTITY_USER", ["status"])
    op.create_table(
        "HIS_IDENTITY_SESSION",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("ended_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("TRUE"), nullable=False),
        sa.CheckConstraint("ended_at IS NULL OR ended_at >= started_at", name="ck_his_identity_session_ended_after_started"),
        sa.ForeignKeyConstraint(["user_id"], ["LIN_IDENTITY_USER.id"], name="fk_his_identity_session_user_id_lin_identity_user"),
        sa.PrimaryKeyConstraint("id", name="pk_his_identity_session"),
    )
    op.create_index("ix_his_identity_session_user_id", "HIS_IDENTITY_SESSION", ["user_id"])
    op.create_index("ix_his_identity_session_is_active", "HIS_IDENTITY_SESSION", ["is_active"])


def downgrade() -> None:
    op.drop_index("ix_his_identity_session_is_active", table_name="HIS_IDENTITY_SESSION")
    op.drop_index("ix_his_identity_session_user_id", table_name="HIS_IDENTITY_SESSION")
    op.drop_table("HIS_IDENTITY_SESSION")
    op.drop_index("ix_lin_identity_user_status", table_name="LIN_IDENTITY_USER")
    op.drop_index("ix_lin_identity_user_role_id", table_name="LIN_IDENTITY_USER")
    op.drop_table("LIN_IDENTITY_USER")
    op.drop_table("REF_IDENTITY_ROLE")
