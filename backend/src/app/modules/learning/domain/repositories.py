from collections.abc import Sequence
from typing import Protocol
from uuid import UUID

from app.modules.learning.domain.entities import (
    Competence,
    LearningPath,
    LearningPathCompetence,
    LearningProgress,
    LearningProgressEvidence,
)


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


class LearningPathRepository(Protocol):
    def create(self, path: LearningPath, competence_ids: Sequence[UUID]) -> LearningPath: ...
    def find_by_id(self, path_id: UUID) -> LearningPath | None: ...
    def list_by_user(self, user_id: UUID) -> Sequence[LearningPath]: ...
    def list_competences_by_path(self, path_id: UUID) -> Sequence[LearningPathCompetence]: ...


class LearningProgressRepository(Protocol):
    def create_initial_for_path(
        self,
        *,
        user_id: UUID,
        path_id: UUID,
        competence_ids: Sequence[UUID],
    ) -> Sequence[LearningProgress]: ...
    def list_by_path(self, path_id: UUID) -> Sequence[LearningProgress]: ...
    def list_by_user(self, user_id: UUID) -> Sequence[LearningProgress]: ...
    def find_by_id(self, progress_id: UUID) -> LearningProgress | None: ...
    def find_by_user_and_competence(
        self, user_id: UUID, competence_id: UUID
    ) -> LearningProgress | None: ...
    def update(self, progress: LearningProgress) -> LearningProgress: ...
    def add_evidence(self, evidence: LearningProgressEvidence) -> LearningProgressEvidence: ...
