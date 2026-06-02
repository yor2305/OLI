"""add assessment mvp

Revision ID: 20260601_0007
Revises: 20260601_0006
Create Date: 2026-06-01
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "20260601_0007"
down_revision = "20260601_0006"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "LIN_ASSESSMENT_EXERCISE",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("competence_id", sa.UUID(), nullable=False),
        sa.Column("title", sa.String(length=150), nullable=False),
        sa.Column("instructions", sa.Text(), nullable=False),
        sa.Column("exercise_type", sa.String(length=30), nullable=False),
        sa.Column("difficulty", sa.String(length=30), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint(
            "exercise_type IN ('CONCEPTUAL', 'PRACTICAL', 'CODE', 'CASE_STUDY')",
            name="ck_lin_assessment_exercise_type",
        ),
        sa.CheckConstraint(
            "difficulty IN ('BASIC', 'INTERMEDIATE', 'ADVANCED')",
            name="ck_lin_assessment_exercise_difficulty",
        ),
        sa.CheckConstraint("status IN ('ACTIVE', 'ARCHIVED')", name="ck_lin_assessment_exercise_status"),
        sa.ForeignKeyConstraint(
            ["competence_id"],
            ["REF_LEARNING_COMPETENCE.id"],
            name="fk_lin_assessment_exercise_competence_id_ref_learning_competence",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_lin_assessment_exercise"),
    )
    op.create_index("ix_lin_assessment_exercise_competence_id", "LIN_ASSESSMENT_EXERCISE", ["competence_id"])
    op.create_index("ix_lin_assessment_exercise_status", "LIN_ASSESSMENT_EXERCISE", ["status"])

    op.create_table(
        "LIN_ASSESSMENT_STUDENT_ANSWER",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("exercise_id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("answer_text", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("submitted_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint("status IN ('SUBMITTED', 'EVALUATED')", name="ck_lin_assessment_student_answer_status"),
        sa.ForeignKeyConstraint(
            ["exercise_id"],
            ["LIN_ASSESSMENT_EXERCISE.id"],
            name="fk_lin_assessment_student_answer_exercise_id_lin_assessment_exercise",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["LIN_IDENTITY_USER.id"],
            name="fk_lin_assessment_student_answer_user_id_lin_identity_user",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_lin_assessment_student_answer"),
    )
    op.create_index("ix_lin_assessment_student_answer_exercise_id", "LIN_ASSESSMENT_STUDENT_ANSWER", ["exercise_id"])
    op.create_index("ix_lin_assessment_student_answer_status", "LIN_ASSESSMENT_STUDENT_ANSWER", ["status"])
    op.create_index("ix_lin_assessment_student_answer_user_id", "LIN_ASSESSMENT_STUDENT_ANSWER", ["user_id"])

    op.create_table(
        "LIN_ASSESSMENT_EVALUATION_RESULT",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("answer_id", sa.UUID(), nullable=False),
        sa.Column("score", sa.Integer(), nullable=False),
        sa.Column("level", sa.String(length=30), nullable=False),
        sa.Column("feedback_summary", sa.String(length=500), nullable=False),
        sa.Column("evaluated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.CheckConstraint("score >= 0 AND score <= 100", name="ck_lin_assessment_evaluation_result_score"),
        sa.CheckConstraint(
            "level IN ('NEEDS_REINFORCEMENT', 'IN_PROGRESS', 'MASTERED')",
            name="ck_lin_assessment_evaluation_result_level",
        ),
        sa.ForeignKeyConstraint(
            ["answer_id"],
            ["LIN_ASSESSMENT_STUDENT_ANSWER.id"],
            name="fk_lin_assessment_evaluation_result_answer_id_lin_assessment_student_answer",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_lin_assessment_evaluation_result"),
        sa.UniqueConstraint("answer_id", name="uq_lin_assessment_evaluation_result_answer"),
    )
    op.create_index("ix_lin_assessment_evaluation_result_answer_id", "LIN_ASSESSMENT_EVALUATION_RESULT", ["answer_id"])
    op.create_index("ix_lin_assessment_evaluation_result_level", "LIN_ASSESSMENT_EVALUATION_RESULT", ["level"])


def downgrade() -> None:
    op.drop_index("ix_lin_assessment_evaluation_result_level", table_name="LIN_ASSESSMENT_EVALUATION_RESULT")
    op.drop_index("ix_lin_assessment_evaluation_result_answer_id", table_name="LIN_ASSESSMENT_EVALUATION_RESULT")
    op.drop_table("LIN_ASSESSMENT_EVALUATION_RESULT")
    op.drop_index("ix_lin_assessment_student_answer_user_id", table_name="LIN_ASSESSMENT_STUDENT_ANSWER")
    op.drop_index("ix_lin_assessment_student_answer_status", table_name="LIN_ASSESSMENT_STUDENT_ANSWER")
    op.drop_index("ix_lin_assessment_student_answer_exercise_id", table_name="LIN_ASSESSMENT_STUDENT_ANSWER")
    op.drop_table("LIN_ASSESSMENT_STUDENT_ANSWER")
    op.drop_index("ix_lin_assessment_exercise_status", table_name="LIN_ASSESSMENT_EXERCISE")
    op.drop_index("ix_lin_assessment_exercise_competence_id", table_name="LIN_ASSESSMENT_EXERCISE")
    op.drop_table("LIN_ASSESSMENT_EXERCISE")
