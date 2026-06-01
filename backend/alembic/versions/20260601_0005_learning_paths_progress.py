"""add learning paths and progress

Revision ID: 20260601_0005
Revises: 20260601_0004
Create Date: 2026-06-01
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "20260601_0005"
down_revision = "20260601_0004"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "LIN_LEARNING_PATH",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("title", sa.String(length=150), nullable=False),
        sa.Column("objective", sa.String(length=500), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint("status IN ('ACTIVE', 'COMPLETED', 'PAUSED')", name="ck_lin_learning_path_status"),
        sa.ForeignKeyConstraint(["user_id"], ["LIN_IDENTITY_USER.id"], name="fk_lin_learning_path_user_id_lin_identity_user"),
        sa.PrimaryKeyConstraint("id", name="pk_lin_learning_path"),
    )
    op.create_index("ix_lin_learning_path_user_id", "LIN_LEARNING_PATH", ["user_id"])
    op.create_index("ix_lin_learning_path_status", "LIN_LEARNING_PATH", ["status"])

    op.create_table(
        "LIN_LEARNING_PATH_COMPETENCE",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("path_id", sa.UUID(), nullable=False),
        sa.Column("competence_id", sa.UUID(), nullable=False),
        sa.Column("sequence_order", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(["path_id"], ["LIN_LEARNING_PATH.id"], name="fk_lin_learning_path_competence_path_id_lin_learning_path"),
        sa.ForeignKeyConstraint(["competence_id"], ["REF_LEARNING_COMPETENCE.id"], name="fk_lin_learning_path_competence_competence_id_ref_learning_competence"),
        sa.PrimaryKeyConstraint("id", name="pk_lin_learning_path_competence"),
        sa.UniqueConstraint("path_id", "competence_id", name="uq_lin_learning_path_competence_path_competence"),
        sa.UniqueConstraint("path_id", "sequence_order", name="uq_lin_learning_path_competence_path_order"),
    )
    op.create_index("ix_lin_learning_path_competence_path_id", "LIN_LEARNING_PATH_COMPETENCE", ["path_id"])
    op.create_index("ix_lin_learning_path_competence_competence_id", "LIN_LEARNING_PATH_COMPETENCE", ["competence_id"])

    op.create_table(
        "LIN_LEARNING_PROGRESS",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("path_id", sa.UUID(), nullable=False),
        sa.Column("competence_id", sa.UUID(), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("evidence_count", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint("status IN ('NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED')", name="ck_lin_learning_progress_status"),
        sa.ForeignKeyConstraint(["user_id"], ["LIN_IDENTITY_USER.id"], name="fk_lin_learning_progress_user_id_lin_identity_user"),
        sa.ForeignKeyConstraint(["path_id"], ["LIN_LEARNING_PATH.id"], name="fk_lin_learning_progress_path_id_lin_learning_path"),
        sa.ForeignKeyConstraint(["competence_id"], ["REF_LEARNING_COMPETENCE.id"], name="fk_lin_learning_progress_competence_id_ref_learning_competence"),
        sa.PrimaryKeyConstraint("id", name="pk_lin_learning_progress"),
        sa.UniqueConstraint("path_id", "competence_id", name="uq_lin_learning_progress_path_competence"),
    )
    op.create_index("ix_lin_learning_progress_user_id", "LIN_LEARNING_PROGRESS", ["user_id"])
    op.create_index("ix_lin_learning_progress_path_id", "LIN_LEARNING_PROGRESS", ["path_id"])
    op.create_index("ix_lin_learning_progress_status", "LIN_LEARNING_PROGRESS", ["status"])


def downgrade() -> None:
    op.drop_index("ix_lin_learning_progress_status", table_name="LIN_LEARNING_PROGRESS")
    op.drop_index("ix_lin_learning_progress_path_id", table_name="LIN_LEARNING_PROGRESS")
    op.drop_index("ix_lin_learning_progress_user_id", table_name="LIN_LEARNING_PROGRESS")
    op.drop_table("LIN_LEARNING_PROGRESS")
    op.drop_index("ix_lin_learning_path_competence_competence_id", table_name="LIN_LEARNING_PATH_COMPETENCE")
    op.drop_index("ix_lin_learning_path_competence_path_id", table_name="LIN_LEARNING_PATH_COMPETENCE")
    op.drop_table("LIN_LEARNING_PATH_COMPETENCE")
    op.drop_index("ix_lin_learning_path_status", table_name="LIN_LEARNING_PATH")
    op.drop_index("ix_lin_learning_path_user_id", table_name="LIN_LEARNING_PATH")
    op.drop_table("LIN_LEARNING_PATH")
