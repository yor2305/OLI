from uuid import UUID

from app.modules.learning.application.dto.diagnostic_dto import LearningDiagnosticSummaryDTO
from app.modules.learning.domain.entities import (
    LearningDiagnosticLevel,
    LearningProgressStatus,
)
from app.modules.learning.domain.repositories import (
    LearningPathRepository,
    LearningProgressRepository,
)


class GetLearningDiagnosticSummaryUseCase:
    def __init__(
        self,
        path_repository: LearningPathRepository,
        progress_repository: LearningProgressRepository,
    ) -> None:
        self._path_repository = path_repository
        self._progress_repository = progress_repository

    def execute(self, user_id: UUID) -> LearningDiagnosticSummaryDTO:
        paths = self._path_repository.list_by_user(user_id)
        progress_items = self._progress_repository.list_by_user(user_id)

        mastered_count = sum(1 for item in progress_items if item.status == LearningProgressStatus.MASTERED)
        in_progress_count = sum(1 for item in progress_items if item.status == LearningProgressStatus.IN_PROGRESS)
        reinforcement_count = sum(
            1 for item in progress_items if item.status == LearningProgressStatus.IN_REINFORCEMENT
        )
        not_started_count = sum(1 for item in progress_items if item.status == LearningProgressStatus.NOT_STARTED)
        evidence_count = sum(item.evidence_count for item in progress_items)

        level, summary, recommended_action = self._diagnose(
            total_paths=len(paths),
            total_progress_items=len(progress_items),
            mastered_count=mastered_count,
            in_progress_count=in_progress_count,
            reinforcement_count=reinforcement_count,
            not_started_count=not_started_count,
            evidence_count=evidence_count,
        )

        return LearningDiagnosticSummaryDTO(
            user_id=user_id,
            level=level,
            summary=summary,
            recommended_action=recommended_action,
            total_paths=len(paths),
            total_progress_items=len(progress_items),
            mastered_count=mastered_count,
            in_progress_count=in_progress_count,
            reinforcement_count=reinforcement_count,
            not_started_count=not_started_count,
            evidence_count=evidence_count,
        )

    @staticmethod
    def _diagnose(
        *,
        total_paths: int,
        total_progress_items: int,
        mastered_count: int,
        in_progress_count: int,
        reinforcement_count: int,
        not_started_count: int,
        evidence_count: int,
    ) -> tuple[LearningDiagnosticLevel, str, str]:
        if total_paths == 0:
            return (
                LearningDiagnosticLevel.NO_ROUTE,
                "El estudiante aun no tiene una ruta de aprendizaje activa.",
                "Crear una ruta inicial con competencias base.",
            )

        if total_progress_items == 0 or evidence_count == 0:
            return (
                LearningDiagnosticLevel.READY_TO_START,
                "La ruta existe, pero todavia no hay evidencia de practica.",
                "Iniciar la primera competencia y registrar evidencia minima.",
            )

        if reinforcement_count > 0:
            return (
                LearningDiagnosticLevel.NEEDS_REINFORCEMENT,
                "Hay competencias que requieren refuerzo antes de avanzar.",
                "Practicar la competencia en refuerzo y registrar nueva evidencia.",
            )

        if mastered_count == total_progress_items and total_progress_items > 0:
            return (
                LearningDiagnosticLevel.MASTERING,
                "La ruta actual esta dominada con evidencia registrada.",
                "Crear una ruta de mayor dificultad o iniciar evaluacion avanzada.",
            )

        if in_progress_count > 0 or not_started_count > 0:
            return (
                LearningDiagnosticLevel.ACTIVE,
                "El estudiante esta avanzando en la ruta con progreso verificable.",
                "Continuar la siguiente competencia pendiente y registrar evidencia.",
            )

        return (
            LearningDiagnosticLevel.ACTIVE,
            "El aprendizaje esta activo y requiere seguimiento continuo.",
            "Revisar el progreso reciente y seleccionar el siguiente ejercicio.",
        )
