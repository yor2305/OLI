from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.db.base import Base


class MCPModel(Base):
    __tablename__ = "REF_MCP"
    __table_args__ = (
        CheckConstraint("status IN ('ACTIVE', 'DEPRECATED')", name="ref_mcp_status"),
        Index("ix_ref_mcp_status", "status"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    description: Mapped[str] = mapped_column(String(500))
    version: Mapped[str] = mapped_column(String(30), default="1.0")
    url: Mapped[str] = mapped_column(String(500), default="")
    status: Mapped[str] = mapped_column(String(30))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class AgentMCPModel(Base):
    __tablename__ = "LIN_AGENT_MCP"
    __table_args__ = (
        UniqueConstraint("agent_id", "mcp_id", name="uq_lin_agent_mcp_agent_mcp"),
        Index("ix_lin_agent_mcp_agent_id", "agent_id"),
        Index("ix_lin_agent_mcp_mcp_id", "mcp_id"),
    )

    agent_id: Mapped[UUID] = mapped_column(
        ForeignKey("LIN_AGENT.id", name="fk_lin_agent_mcp_agent_id_lin_agent"),
        primary_key=True,
    )
    mcp_id: Mapped[UUID] = mapped_column(
        ForeignKey("REF_MCP.id", name="fk_lin_agent_mcp_mcp_id_ref_mcp"),
        primary_key=True,
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
