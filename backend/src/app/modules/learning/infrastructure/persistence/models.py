from datetime import datetime
from uuid import UUID

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, Index, Integer, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.db.base import Base


class CompetenceModel(Base):
    __tablename__ = "REF_LEARNING_COMPETENCE"
    __table_args__ = (
        CheckConstraint(
            "level IN ('BASIC', 'INTERMEDIATE', 'ADVANCED')",
            name="ck_ref_learning_competence_level",
        ),
        Index("ix_ref_learning_competence_domain", "domain"),
        Index("ix_ref_learning_competence_active", "is_active"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(50), unique=True)
    name: Mapped[str] = mapped_column(String(150))
    description: Mapped[str] = mapped_column(String(500))
    domain: Mapped[str] = mapped_column(String(80))
    level: Mapped[str] = mapped_column(String(30))
    is_active: Mapped[bool] = mapped_column(Boolean, server_default="true")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )


class LearningPathModel(Base):
    __tablename__ = "LIN_LEARNING_PATH"
    __table_args__ = (
        CheckConstraint(
            "status IN ('ACTIVE', 'COMPLETED', 'PAUSED')",
            name="ck_lin_learning_path_status",
        ),
        Index("ix_lin_learning_path_user_id", "user_id"),
        Index("ix_lin_learning_path_status", "status"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_IDENTITY_USER.id", name="fk_lin_learning_path_user_id_lin_identity_user"))
    title: Mapped[str] = mapped_column(String(150))
    objective: Mapped[str] = mapped_column(String(500))
    status: Mapped[str] = mapped_column(String(30))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )


class LearningPathCompetenceModel(Base):
    __tablename__ = "LIN_LEARNING_PATH_COMPETENCE"
    __table_args__ = (
        UniqueConstraint("path_id", "competence_id", name="uq_lin_learning_path_competence_path_competence"),
        UniqueConstraint("path_id", "sequence_order", name="uq_lin_learning_path_competence_path_order"),
        Index("ix_lin_learning_path_competence_path_id", "path_id"),
        Index("ix_lin_learning_path_competence_competence_id", "competence_id"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    path_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_LEARNING_PATH.id", name="fk_lin_learning_path_competence_path_id_lin_learning_path"))
    competence_id: Mapped[UUID] = mapped_column(ForeignKey("REF_LEARNING_COMPETENCE.id", name="fk_lpc_competence_id_ref_learning_competence"))
    sequence_order: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class LearningProgressModel(Base):
    __tablename__ = "LIN_LEARNING_PROGRESS"
    __table_args__ = (
        CheckConstraint(
            "status IN ('NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED')",
            name="ck_lin_learning_progress_status",
        ),
        UniqueConstraint("path_id", "competence_id", name="uq_lin_learning_progress_path_competence"),
        Index("ix_lin_learning_progress_user_id", "user_id"),
        Index("ix_lin_learning_progress_user_status", "user_id", "status"),
        Index("ix_lin_learning_progress_user_competence", "user_id", "competence_id"),
        Index("ix_lin_learning_progress_path_id", "path_id"),
        Index("ix_lin_learning_progress_competence_id", "competence_id"),
        Index("ix_lin_learning_progress_status", "status"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_IDENTITY_USER.id", name="fk_lin_learning_progress_user_id_lin_identity_user"))
    path_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_LEARNING_PATH.id", name="fk_lin_learning_progress_path_id_lin_learning_path"))
    competence_id: Mapped[UUID] = mapped_column(ForeignKey("REF_LEARNING_COMPETENCE.id", name="fk_lp_competence_id_ref_learning_competence"))
    status: Mapped[str] = mapped_column(String(30))
    evidence_count: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )


class LearningProgressEvidenceModel(Base):
    __tablename__ = "HIS_LEARNING_PROGRESS_EVIDENCE"
    __table_args__ = (
        CheckConstraint(
            "previous_status IN ('NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED')",
            name="ck_his_learning_progress_evidence_previous_status",
        ),
        CheckConstraint(
            "new_status IN ('NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED')",
            name="ck_his_learning_progress_evidence_new_status",
        ),
        Index("ix_his_learning_progress_evidence_progress_id", "progress_id"),
        Index("ix_his_learning_progress_evidence_created_at", "created_at"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    progress_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_LEARNING_PROGRESS.id", name="fk_his_lpe_progress_id_lin_learning_progress"))
    previous_status: Mapped[str] = mapped_column(String(30))
    new_status: Mapped[str] = mapped_column(String(30))
    evidence_type: Mapped[str] = mapped_column(String(40))
    evidence_summary: Mapped[str] = mapped_column(String(500))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
