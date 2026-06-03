from collections.abc import Sequence
from uuid import UUID, uuid4

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.modules.learning.domain.entities import (
    Competence,
    CompetenceLevel,
    LearningPath,
    LearningPathCompetence,
    LearningPathStatus,
    LearningProgress,
    LearningProgressEvidence,
    LearningProgressStatus,
)
from app.modules.learning.domain.errors import DuplicateCompetenceCodeError
from app.modules.learning.domain.repositories import (
    CompetenceRepository,
    LearningPathRepository,
    LearningProgressRepository,
)
from app.modules.learning.infrastructure.persistence.models import (
    CompetenceModel,
    LearningPathCompetenceModel,
    LearningPathModel,
    LearningProgressEvidenceModel,
    LearningProgressModel,
)


class SqlAlchemyCompetenceRepository(CompetenceRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, competence: Competence) -> Competence:
        model = CompetenceModel(
            id=competence.id,
            code=competence.code,
            name=competence.name,
            description=competence.description,
            domain=competence.domain,
            level=competence.level.value,
            is_active=competence.is_active,
        )
        self._session.add(model)
        try:
            self._session.flush()
        except IntegrityError:
            self._session.rollback()
            existing = self.find_by_code(competence.code)
            if existing is not None:
                raise DuplicateCompetenceCodeError(
                    f"La competencia {competence.code} ya existe"
                )
            raise
        self._session.refresh(model)
        return self._to_entity(model)

    def find_by_id(self, competence_id: UUID) -> Competence | None:
        model = self._session.get(CompetenceModel, competence_id)
        return self._to_entity(model) if model else None

    def find_by_ids(self, competence_ids: Sequence[UUID]) -> Sequence[Competence]:
        if not competence_ids:
            return []
        models = self._session.scalars(
            select(CompetenceModel).where(CompetenceModel.id.in_(list(competence_ids)))
        ).all()
        return [self._to_entity(model) for model in models]

    def find_by_code(self, code: str) -> Competence | None:
        model = self._session.scalar(select(CompetenceModel).where(CompetenceModel.code == code))
        return self._to_entity(model) if model else None

    def list_all(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        domain: str | None = None,
        active_only: bool = True,
    ) -> Sequence[Competence]:
        stmt = select(CompetenceModel)
        if domain is not None:
            stmt = stmt.where(CompetenceModel.domain == domain)
        if active_only:
            stmt = stmt.where(CompetenceModel.is_active.is_(True))
        stmt = stmt.order_by(CompetenceModel.domain.asc(), CompetenceModel.name.asc()).offset(offset).limit(limit)
        models = self._session.scalars(stmt).all()
        return [self._to_entity(model) for model in models]

    @staticmethod
    def _to_entity(model: CompetenceModel) -> Competence:
        return Competence(
            id=model.id,
            code=model.code,
            name=model.name,
            description=model.description,
            domain=model.domain,
            level=CompetenceLevel(model.level),
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )


class SqlAlchemyLearningPathRepository(LearningPathRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, path: LearningPath, competence_ids: Sequence[UUID]) -> LearningPath:
        model = LearningPathModel(
            id=path.id,
            user_id=path.user_id,
            title=path.title,
            objective=path.objective,
            status=path.status.value,
        )
        self._session.add(model)
        self._session.flush()
        for index, competence_id in enumerate(competence_ids, start=1):
            self._session.add(
                LearningPathCompetenceModel(
                    id=uuid4(),
                    path_id=path.id,
                    competence_id=competence_id,
                    sequence_order=index,
                )
            )
        self._session.flush()
        self._session.refresh(model)
        return self._to_entity(model)

    def list_by_user(self, user_id: UUID) -> Sequence[LearningPath]:
        models = self._session.scalars(
            select(LearningPathModel)
            .where(LearningPathModel.user_id == user_id)
            .order_by(LearningPathModel.created_at.desc())
        ).all()
        return [self._to_entity(model) for model in models]

    def find_by_id(self, path_id: UUID) -> LearningPath | None:
        model = self._session.get(LearningPathModel, path_id)
        return self._to_entity(model) if model else None

    def list_competences_by_path(self, path_id: UUID) -> Sequence[LearningPathCompetence]:
        models = self._session.scalars(
            select(LearningPathCompetenceModel)
            .where(LearningPathCompetenceModel.path_id == path_id)
            .order_by(LearningPathCompetenceModel.sequence_order.asc())
        ).all()
        return [
            LearningPathCompetence(
                path_id=model.path_id,
                competence_id=model.competence_id,
                sequence_order=model.sequence_order,
            )
            for model in models
        ]

    @staticmethod
    def _to_entity(model: LearningPathModel) -> LearningPath:
        return LearningPath(
            id=model.id,
            user_id=model.user_id,
            title=model.title,
            objective=model.objective,
            status=LearningPathStatus(model.status),
            created_at=model.created_at,
            updated_at=model.updated_at,
        )


class SqlAlchemyLearningProgressRepository(LearningProgressRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def create_initial_for_path(
        self,
        *,
        user_id: UUID,
        path_id: UUID,
        competence_ids: Sequence[UUID],
    ) -> Sequence[LearningProgress]:
        models: list[LearningProgressModel] = []
        for competence_id in competence_ids:
            model = LearningProgressModel(
                id=uuid4(),
                user_id=user_id,
                path_id=path_id,
                competence_id=competence_id,
                status=LearningProgressStatus.NOT_STARTED.value,
                evidence_count=0,
            )
            self._session.add(model)
            models.append(model)
        self._session.flush()
        for model in models:
            self._session.refresh(model)
        return [self._to_entity(model) for model in models]

    def list_by_path(self, path_id: UUID) -> Sequence[LearningProgress]:
        models = self._session.scalars(
            select(LearningProgressModel)
            .where(LearningProgressModel.path_id == path_id)
            .order_by(LearningProgressModel.created_at.asc())
        ).all()
        return [self._to_entity(model) for model in models]

    def list_by_user(self, user_id: UUID) -> Sequence[LearningProgress]:
        models = self._session.scalars(
            select(LearningProgressModel)
            .where(LearningProgressModel.user_id == user_id)
            .order_by(LearningProgressModel.updated_at.desc())
        ).all()
        return [self._to_entity(model) for model in models]

    def find_by_id(self, progress_id: UUID) -> LearningProgress | None:
        model = self._session.get(LearningProgressModel, progress_id)
        return self._to_entity(model) if model else None

    def find_by_user_and_competence(
        self, user_id: UUID, competence_id: UUID
    ) -> LearningProgress | None:
        model = self._session.scalar(
            select(LearningProgressModel)
            .where(
                LearningProgressModel.user_id == user_id,
                LearningProgressModel.competence_id == competence_id,
            )
            .order_by(LearningProgressModel.updated_at.desc())
        )
        return self._to_entity(model) if model else None

    def update(self, progress: LearningProgress) -> LearningProgress:
        model = self._session.get(LearningProgressModel, progress.id)
        if model is None:
            raise ValueError(f"Progreso no encontrado: {progress.id}")
        model.status = progress.status.value
        model.evidence_count = progress.evidence_count
        self._session.flush()
        self._session.refresh(model)
        return self._to_entity(model)

    def add_evidence(self, evidence: LearningProgressEvidence) -> LearningProgressEvidence:
        model = LearningProgressEvidenceModel(
            id=evidence.id,
            progress_id=evidence.progress_id,
            previous_status=evidence.previous_status.value,
            new_status=evidence.new_status.value,
            evidence_type=evidence.evidence_type,
            evidence_summary=evidence.evidence_summary,
        )
        self._session.add(model)
        self._session.flush()
        self._session.refresh(model)
        return LearningProgressEvidence(
            id=model.id,
            progress_id=model.progress_id,
            previous_status=LearningProgressStatus(model.previous_status),
            new_status=LearningProgressStatus(model.new_status),
            evidence_type=model.evidence_type,
            evidence_summary=model.evidence_summary,
            created_at=model.created_at,
        )

    @staticmethod
    def _to_entity(model: LearningProgressModel) -> LearningProgress:
        return LearningProgress(
            id=model.id,
            user_id=model.user_id,
            path_id=model.path_id,
            competence_id=model.competence_id,
            status=LearningProgressStatus(model.status),
            evidence_count=model.evidence_count,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )
