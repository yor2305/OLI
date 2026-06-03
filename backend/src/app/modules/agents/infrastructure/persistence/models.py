from datetime import datetime
from uuid import UUID

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, Index, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared.db.base import Base


class AgentSpecializationModel(Base):
    __tablename__ = "REF_AGENT_SPECIALIZATION"
    __table_args__ = (
        CheckConstraint(
            "code IN ('PROGRAMMING', 'CYBERSECURITY', 'CLOUD')",
            name="ref_agent_specialization_code",
        ),
    )

    code: Mapped[str] = mapped_column(String(40), primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    description: Mapped[str] = mapped_column(String(500))
    is_active: Mapped[bool] = mapped_column(Boolean, server_default="true")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class AgentModel(Base):
    __tablename__ = "LIN_AGENT"
    __table_args__ = (
        CheckConstraint(
            "status IN ('ACTIVE', 'DRAFT', 'DEPRECATED')",
            name="lin_agent_status",
        ),
        Index("ix_lin_agent_specialization_code", "specialization_code"),
        Index("ix_lin_agent_status", "status"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    specialization_code: Mapped[str] = mapped_column(
        String(40),
        ForeignKey("REF_AGENT_SPECIALIZATION.code", name="fk_lin_agent_specialization_code_ref_agent_specialization"),
    )
    description: Mapped[str] = mapped_column(String(500))
    status: Mapped[str] = mapped_column(String(30))
    icon: Mapped[str] = mapped_column(String(100), default="")
    accent_color: Mapped[str] = mapped_column(String(20), default="#6366f1")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    specialization = relationship("AgentSpecializationModel", lazy="joined")
