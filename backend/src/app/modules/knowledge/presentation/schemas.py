from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class MCPResponse(BaseModel):
    id: UUID
    name: str
    description: str
    version: str
    url: str
    status: str
    created_at: datetime
