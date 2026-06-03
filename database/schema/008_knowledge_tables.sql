-- Snapshot documental Knowledge MVP.
-- Fuente ejecutable: backend/alembic/versions/aea99d21aa8d_add_knowledge_tables.py

CREATE TABLE "REF_MCP" (
    id UUID PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(500) NOT NULL,
    version VARCHAR(30) NOT NULL,
    url VARCHAR(500) NOT NULL,
    status VARCHAR(30) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT ck_ref_mcp_status CHECK (status IN ('ACTIVE', 'DEPRECATED')),
    CONSTRAINT uq_ref_mcp_name UNIQUE (name)
);

CREATE INDEX ix_ref_mcp_status ON "REF_MCP" (status);

CREATE TABLE "LIN_AGENT_MCP" (
    agent_id UUID NOT NULL,
    mcp_id UUID NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT pk_lin_agent_mcp PRIMARY KEY (agent_id, mcp_id),
    CONSTRAINT fk_lin_agent_mcp_agent_id_lin_agent FOREIGN KEY (agent_id) REFERENCES "LIN_AGENT"(id),
    CONSTRAINT fk_lin_agent_mcp_mcp_id_ref_mcp FOREIGN KEY (mcp_id) REFERENCES "REF_MCP"(id),
    CONSTRAINT uq_lin_agent_mcp_agent_mcp UNIQUE (agent_id, mcp_id)
);

CREATE INDEX ix_lin_agent_mcp_agent_id ON "LIN_AGENT_MCP" (agent_id);
CREATE INDEX ix_lin_agent_mcp_mcp_id ON "LIN_AGENT_MCP" (mcp_id);
