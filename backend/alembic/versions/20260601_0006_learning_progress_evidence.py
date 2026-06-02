"""add learning progress evidence history

Revision ID: 20260601_0006
Revises: 20260601_0005
Create Date: 2026-06-01
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "20260601_0006"
down_revision = "20260601_0005"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "HIS_LEARNING_PROGRESS_EVIDENCE",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("progress_id", sa.UUID(), nullable=False),
        sa.Column("previous_status", sa.String(length=30), nullable=False),
        sa.Column("new_status", sa.String(length=30), nullable=False),
        sa.Column("evidence_type", sa.String(length=40), nullable=False),
        sa.Column("evidence_summary", sa.String(length=500), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint(
            "previous_status IN ('NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED')",
            name="ck_his_learning_progress_evidence_previous_status",
        ),
        sa.CheckConstraint(
            "new_status IN ('NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED')",
            name="ck_his_learning_progress_evidence_new_status",
        ),
        sa.ForeignKeyConstraint(
            ["progress_id"],
            ["LIN_LEARNING_PROGRESS.id"],
            name="fk_his_learning_progress_evidence_progress_id_lin_learning_progress",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_his_learning_progress_evidence"),
    )
    op.create_index(
        "ix_his_learning_progress_evidence_progress_id",
        "HIS_LEARNING_PROGRESS_EVIDENCE",
        ["progress_id"],
    )
    op.create_index(
        "ix_his_learning_progress_evidence_created_at",
        "HIS_LEARNING_PROGRESS_EVIDENCE",
        ["created_at"],
    )


def downgrade() -> None:
    op.drop_index("ix_his_learning_progress_evidence_created_at", table_name="HIS_LEARNING_PROGRESS_EVIDENCE")
    op.drop_index("ix_his_learning_progress_evidence_progress_id", table_name="HIS_LEARNING_PROGRESS_EVIDENCE")
    op.drop_table("HIS_LEARNING_PROGRESS_EVIDENCE")
