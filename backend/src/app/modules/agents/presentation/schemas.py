from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class AgentResponse(BaseModel):
    id: UUID
    name: str
    specialization_code: str
    description: str
    status: str
    icon: str
    accent_color: str
    created_at: datetime
