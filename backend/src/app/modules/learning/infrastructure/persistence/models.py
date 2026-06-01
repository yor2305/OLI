from datetime import datetime
from uuid import UUID

from sqlalchemy import Boolean, CheckConstraint, DateTime, Index, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.db.base import Base


class CompetenceModel(Base):
    __tablename__ = "REF_LEARNING_COMPETENCE"
    __table_args__ = (
        CheckConstraint(
            "level IN ('BASIC', 'INTERMEDIATE', 'ADVANCED')",
            name="ref_learning_competence_level",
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
