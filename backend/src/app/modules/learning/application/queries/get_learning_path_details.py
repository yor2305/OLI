from uuid import UUID

from app.modules.learning.application.dto.learning_path_dto import (
    LearningPathCompetenceProgressDTO,
    LearningPathDetailsDTO,
)
from app.modules.learning.application.errors import LearningPathNotFoundError
from app.modules.learning.domain.repositories import (
    CompetenceRepository,
    LearningPathRepository,
    LearningProgressRepository,
)


class GetLearningPathDetailsUseCase:
    def __init__(
        self,
        path_repository: LearningPathRepository,
        progress_repository: LearningProgressRepository,
        competence_repository: CompetenceRepository,
    ) -> None:
        self._path_repository = path_repository
        self._progress_repository = progress_repository
        self._competence_repository = competence_repository

    def execute(self, path_id: UUID) -> LearningPathDetailsDTO:
        path = self._path_repository.find_by_id(path_id)
        if path is None:
            raise LearningPathNotFoundError(f"Ruta de aprendizaje no encontrada: {path_id}")

        path_competences = sorted(
            self._path_repository.list_competences_by_path(path_id),
            key=lambda item: item.sequence_order,
        )
        progress_by_competence = {
            item.competence_id: item
            for item in self._progress_repository.list_by_path(path_id)
        }
        # Carga en lote para evitar N+1: una sola consulta por todas las competencias.
        competence_by_id = {
            competence.id: competence
            for competence in self._competence_repository.find_by_ids(
                [item.competence_id for item in path_competences]
            )
        }

        competence_details: list[LearningPathCompetenceProgressDTO] = []
        for path_competence in path_competences:
            competence = competence_by_id.get(path_competence.competence_id)
            if competence is None:
                continue
            progress = progress_by_competence.get(path_competence.competence_id)
            competence_details.append(
                LearningPathCompetenceProgressDTO(
                    sequence_order=path_competence.sequence_order,
                    competence_id=competence.id,
                    competence_code=competence.code,
                    competence_name=competence.name,
                    competence_description=competence.description,
                    competence_domain=competence.domain,
                    competence_level=competence.level.value,
                    progress_id=progress.id if progress else None,
                    progress_status=progress.status if progress else None,
                    evidence_count=progress.evidence_count if progress else 0,
                )
            )

        return LearningPathDetailsDTO(
            id=path.id,
            user_id=path.user_id,
            title=path.title,
            objective=path.objective,
            status=path.status,
            created_at=path.created_at,
            updated_at=path.updated_at,
            competences=competence_details,
        )
