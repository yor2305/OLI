from collections.abc import Sequence
from typing import Protocol
from uuid import UUID

from app.modules.learning.domain.entities import Competence


class CompetenceRepository(Protocol):
    def create(self, competence: Competence) -> Competence: ...
    def find_by_id(self, competence_id: UUID) -> Competence | None: ...
    def find_by_code(self, code: str) -> Competence | None: ...
    def list_all(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        domain: str | None = None,
        active_only: bool = True,
    ) -> Sequence[Competence]: ...
