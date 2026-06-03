from collections.abc import Sequence
from uuid import UUID

from app.modules.learning.application.dto.recommendation_dto import (
    LearningNextStepRecommendationDTO,
)
from app.modules.learning.domain.entities import (
    Competence,
    LearningProgress,
    LearningProgressStatus,
    LearningRecommendationAction,
    LearningRecommendationPriority,
)
from app.modules.learning.domain.repositories import (
    CompetenceRepository,
    LearningPathRepository,
    LearningProgressRepository,
)


class GetLearningNextStepRecommendationUseCase:
    def __init__(
        self,
        path_repository: LearningPathRepository,
        progress_repository: LearningProgressRepository,
        competence_repository: CompetenceRepository,
    ) -> None:
        self._path_repository = path_repository
        self._progress_repository = progress_repository
        self._competence_repository = competence_repository

    def execute(self, user_id: UUID) -> LearningNextStepRecommendationDTO:
        paths = self._path_repository.list_by_user(user_id)
        progress_items = self._progress_repository.list_by_user(user_id)

        if not paths:
            return LearningNextStepRecommendationDTO(
                user_id=user_id,
                action=LearningRecommendationAction.CREATE_ROUTE,
                priority=LearningRecommendationPriority.HIGH,
                title="Crear una ruta inicial",
                description="OLI necesita una ruta con competencias base para diagnosticar y guiar tu aprendizaje.",
                reason="No hay rutas de aprendizaje asociadas al estudiante.",
            )

        if not progress_items:
            active_path = paths[0]
            return LearningNextStepRecommendationDTO(
                user_id=user_id,
                action=LearningRecommendationAction.START_PRACTICE,
                priority=LearningRecommendationPriority.HIGH,
                title="Iniciar practica guiada",
                description="La ruta existe, pero todavia no tiene progreso registrado.",
                reason="No hay competencias con estado de progreso para la ruta actual.",
                path_id=active_path.id,
            )

        selected_progress = self._select_progress(progress_items)
        if selected_progress is None:
            return LearningNextStepRecommendationDTO(
                user_id=user_id,
                action=LearningRecommendationAction.ADVANCED_ASSESSMENT,
                priority=LearningRecommendationPriority.MEDIUM,
                title="Avanzar a evaluacion de mayor dificultad",
                description="La ruta actual aparece dominada con evidencia registrada.",
                reason="Todas las competencias disponibles estan dominadas.",
                path_id=paths[0].id,
            )

        competence = self._competence_repository.find_by_id(selected_progress.competence_id)
        return self._build_recommendation(user_id, selected_progress, competence)

    @staticmethod
    def _select_progress(progress_items: Sequence[LearningProgress]) -> LearningProgress | None:
        return (
            next((item for item in progress_items if item.status == LearningProgressStatus.IN_REINFORCEMENT), None)
            or next((item for item in progress_items if item.status == LearningProgressStatus.IN_PROGRESS), None)
            or next((item for item in progress_items if item.status == LearningProgressStatus.NOT_STARTED), None)
        )

    @staticmethod
    def _build_recommendation(
        user_id: UUID,
        progress: LearningProgress,
        competence: Competence | None,
    ) -> LearningNextStepRecommendationDTO:
        competence_name = competence.name if competence else "competencia pendiente"
        competence_description = competence.description if competence else None

        if progress.status == LearningProgressStatus.IN_REINFORCEMENT:
            return LearningNextStepRecommendationDTO(
                user_id=user_id,
                action=LearningRecommendationAction.REINFORCE,
                priority=LearningRecommendationPriority.HIGH,
                title=f"Reforzar {competence_name}",
                description=competence_description or "Practica nuevamente la competencia marcada para refuerzo.",
                reason="Existe una competencia en estado de refuerzo y debe atenderse antes de avanzar.",
                competence_id=progress.competence_id,
                competence_name=competence.name if competence else None,
                competence_description=competence_description,
                progress_id=progress.id,
                path_id=progress.path_id,
            )

        if progress.status == LearningProgressStatus.IN_PROGRESS:
            return LearningNextStepRecommendationDTO(
                user_id=user_id,
                action=LearningRecommendationAction.CONTINUE_PRACTICE,
                priority=LearningRecommendationPriority.MEDIUM,
                title=f"Continuar {competence_name}",
                description=competence_description or "Continua practicando y registra evidencia de aprendizaje.",
                reason="La competencia ya esta iniciada y necesita mas evidencia antes de dominarse.",
                competence_id=progress.competence_id,
                competence_name=competence.name if competence else None,
                competence_description=competence_description,
                progress_id=progress.id,
                path_id=progress.path_id,
            )

        return LearningNextStepRecommendationDTO(
            user_id=user_id,
            action=LearningRecommendationAction.START_PRACTICE,
            priority=LearningRecommendationPriority.MEDIUM,
            title=f"Practicar {competence_name}",
            description=competence_description or "Inicia esta competencia y registra la primera evidencia.",
            reason="Es la siguiente competencia pendiente sin evidencia registrada.",
            competence_id=progress.competence_id,
            competence_name=competence.name if competence else None,
            competence_description=competence_description,
            progress_id=progress.id,
            path_id=progress.path_id,
        )
