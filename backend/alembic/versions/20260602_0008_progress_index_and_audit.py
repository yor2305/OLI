"""add learning progress competence index and path-competence audit column

Revision ID: 20260602_0008
Revises: 20260601_0007
Create Date: 2026-06-02
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "20260602_0008"
down_revision = "20260601_0007"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # DB-04: índice faltante en FK competence_id usado en joins de progreso.
    op.create_index(
        "ix_lin_learning_progress_competence_id",
        "LIN_LEARNING_PROGRESS",
        ["competence_id"],
    )
    # DB-06: columna de auditoría en la tabla de unión ruta-competencia.
    op.add_column(
        "LIN_LEARNING_PATH_COMPETENCE",
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
    )


def downgrade() -> None:
    op.drop_column("LIN_LEARNING_PATH_COMPETENCE", "created_at")
    op.drop_index(
        "ix_lin_learning_progress_competence_id",
        table_name="LIN_LEARNING_PROGRESS",
    )
