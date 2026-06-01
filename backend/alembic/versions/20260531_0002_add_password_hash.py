"""add password_hash to LIN_IDENTITY_USER

Revision ID: 20260531_0002
Revises: 20260531_0001
Create Date: 2026-05-31
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "20260531_0002"
down_revision = "20260531_0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "LIN_IDENTITY_USER",
        sa.Column("password_hash", sa.String(length=255), nullable=False, server_default=""),
    )
    op.alter_column("LIN_IDENTITY_USER", "password_hash", server_default=None)


def downgrade() -> None:
    op.drop_column("LIN_IDENTITY_USER", "password_hash")
