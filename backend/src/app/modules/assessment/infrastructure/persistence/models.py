from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.db.base import Base


class AssessmentExerciseModel(Base):
    __tablename__ = "LIN_ASSESSMENT_EXERCISE"
    __table_args__ = (
        CheckConstraint(
            "exercise_type IN ('CONCEPTUAL', 'PRACTICAL', 'CODE', 'CASE_STUDY')",
            name="ck_lin_assessment_exercise_type",
        ),
        CheckConstraint(
            "difficulty IN ('BASIC', 'INTERMEDIATE', 'ADVANCED')",
            name="ck_lin_assessment_exercise_difficulty",
        ),
        CheckConstraint(
            "status IN ('ACTIVE', 'ARCHIVED')",
            name="ck_lin_assessment_exercise_status",
        ),
        Index("ix_lin_assessment_exercise_competence_id", "competence_id"),
        Index("ix_lin_assessment_exercise_status", "status"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    competence_id: Mapped[UUID] = mapped_column(ForeignKey("REF_LEARNING_COMPETENCE.id", name="fk_lae_competence_id_ref_learning_competence"))
    title: Mapped[str] = mapped_column(String(150))
    instructions: Mapped[str] = mapped_column(Text)
    exercise_type: Mapped[str] = mapped_column(String(30))
    difficulty: Mapped[str] = mapped_column(String(30))
    status: Mapped[str] = mapped_column(String(30))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )


class StudentAnswerModel(Base):
    __tablename__ = "LIN_ASSESSMENT_STUDENT_ANSWER"
    __table_args__ = (
        CheckConstraint(
            "status IN ('SUBMITTED', 'EVALUATED')",
            name="ck_lin_assessment_student_answer_status",
        ),
        Index("ix_lin_assessment_student_answer_user_id", "user_id"),
        Index("ix_lin_assessment_student_answer_user_exercise", "user_id", "exercise_id"),
        Index("ix_lin_assessment_student_answer_exercise_id", "exercise_id"),
        Index("ix_lin_assessment_student_answer_status", "status"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    exercise_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_ASSESSMENT_EXERCISE.id", name="fk_asa_exercise_id_lin_assessment_exercise"))
    user_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_IDENTITY_USER.id", name="fk_asa_user_id_lin_identity_user"))
    answer_text: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(30))
    submitted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )


class EvaluationResultModel(Base):
    __tablename__ = "LIN_ASSESSMENT_EVALUATION_RESULT"
    __table_args__ = (
        CheckConstraint("score >= 0 AND score <= 100", name="ck_lin_assessment_evaluation_result_score"),
        CheckConstraint(
            "level IN ('NEEDS_REINFORCEMENT', 'IN_PROGRESS', 'MASTERED')",
            name="ck_lin_assessment_evaluation_result_level",
        ),
        UniqueConstraint("answer_id", name="uq_lin_assessment_evaluation_result_answer"),
        Index("ix_lin_assessment_evaluation_result_answer_id", "answer_id"),
        Index("ix_lin_assessment_evaluation_result_level", "level"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    answer_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_ASSESSMENT_STUDENT_ANSWER.id", name="fk_aer_answer_id_lin_assessment_student_answer"))
    score: Mapped[int] = mapped_column(Integer)
    level: Mapped[str] = mapped_column(String(30))
    feedback_summary: Mapped[str] = mapped_column(String(500))
    evaluated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
