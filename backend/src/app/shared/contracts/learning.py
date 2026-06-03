from dataclasses import dataclass
from typing import Protocol
from uuid import UUID


@dataclass(frozen=True)
class LearningProgressSyncCommand:
    user_id: UUID
    competence_id: UUID
    status: str
    evidence_type: str
    evidence_summary: str


class LearningProgressSyncPort(Protocol):
    def sync_from_assessment(self, command: LearningProgressSyncCommand) -> None: ...
