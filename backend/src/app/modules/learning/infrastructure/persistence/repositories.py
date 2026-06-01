from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.modules.learning.domain.entities import Competence, CompetenceLevel
from app.modules.learning.domain.errors import DuplicateCompetenceCodeError
from app.modules.learning.domain.repositories import CompetenceRepository
from app.modules.learning.infrastructure.persistence.models import CompetenceModel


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
