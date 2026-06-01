from collections.abc import Sequence

from app.modules.learning.application.dto.competence_dto import CompetenceDTO
from app.modules.learning.domain.repositories import CompetenceRepository


class ListCompetencesUseCase:
    def __init__(self, competence_repository: CompetenceRepository) -> None:
        self._competence_repository = competence_repository

    def execute(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        domain: str | None = None,
        active_only: bool = True,
    ) -> Sequence[CompetenceDTO]:
        normalized_domain = domain.strip().upper() if domain else None
        competences = self._competence_repository.list_all(
            offset=offset,
            limit=limit,
            domain=normalized_domain,
            active_only=active_only,
        )
        return [CompetenceDTO.from_entity(c) for c in competences]
