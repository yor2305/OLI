"""add learning competence catalog

Revision ID: 20260601_0004
Revises: 20260531_0003
Create Date: 2026-06-01
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "20260601_0004"
down_revision = "20260531_0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "REF_LEARNING_COMPETENCE",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("code", sa.String(length=50), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("description", sa.String(length=500), nullable=False),
        sa.Column("domain", sa.String(length=80), nullable=False),
        sa.Column("level", sa.String(length=30), nullable=False),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("TRUE"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint(
            "level IN ('BASIC', 'INTERMEDIATE', 'ADVANCED')",
            name="ck_ref_learning_competence_level",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_ref_learning_competence"),
        sa.UniqueConstraint("code", name="uq_ref_learning_competence_code"),
    )
    op.create_index("ix_ref_learning_competence_domain", "REF_LEARNING_COMPETENCE", ["domain"])
    op.create_index("ix_ref_learning_competence_active", "REF_LEARNING_COMPETENCE", ["is_active"])


def downgrade() -> None:
    op.drop_index("ix_ref_learning_competence_active", table_name="REF_LEARNING_COMPETENCE")
    op.drop_index("ix_ref_learning_competence_domain", table_name="REF_LEARNING_COMPETENCE")
    op.drop_table("REF_LEARNING_COMPETENCE")
