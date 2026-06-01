from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class RoleResponse(BaseModel):
    id: UUID
    code: str
    name: str
    description: str | None
    created_at: datetime
