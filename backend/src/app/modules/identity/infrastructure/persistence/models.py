from datetime import datetime
from uuid import UUID

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    String,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.db.base import Base


class RoleModel(Base):
    __tablename__ = "REF_IDENTITY_ROLE"

    id: Mapped[UUID] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(30), unique=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class UserModel(Base):
    __tablename__ = "LIN_IDENTITY_USER"
    __table_args__ = (
        CheckConstraint("status IN ('ACTIVE', 'INACTIVE', 'BLOCKED')", name="ck_lin_identity_user_status"),
        Index("ix_lin_identity_user_role_id", "role_id"),
        Index("ix_lin_identity_user_status", "status"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(150))
    email: Mapped[str] = mapped_column(String(150), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(String(30))
    role_id: Mapped[UUID] = mapped_column(ForeignKey("REF_IDENTITY_ROLE.id", name="fk_lin_identity_user_role_id_ref_identity_role"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class SessionModel(Base):
    __tablename__ = "HIS_IDENTITY_SESSION"
    __table_args__ = (
        CheckConstraint("ended_at IS NULL OR ended_at >= started_at", name="ck_his_identity_session_ended_after_started"),
        Index("ix_his_identity_session_user_active", "user_id", "is_active"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_IDENTITY_USER.id", name="fk_his_identity_session_user_id_lin_identity_user"))
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    ended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, server_default="true")


class UserAuditLogModel(Base):
    __tablename__ = "AUD_IDENTITY_USER_LOG"
    __table_args__ = (
        Index("ix_aud_identity_user_log_user_id", "user_id"),
        Index("ix_aud_identity_user_log_action", "action"),
        Index("ix_aud_identity_user_log_created_at", "created_at"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("LIN_IDENTITY_USER.id", name="fk_aud_identity_user_log_user_id_lin_identity_user"))
    action: Mapped[str] = mapped_column(String(50))
    previous_values: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    new_values: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    performed_by: Mapped[UUID | None] = mapped_column(ForeignKey("LIN_IDENTITY_USER.id", name="fk_aud_identity_user_log_performed_by_lin_identity_user"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
