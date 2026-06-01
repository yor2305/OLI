from collections.abc import Sequence
from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.modules.identity.domain.entities import (
    Role,
    Session as SessionEntity,
    User,
    UserStatus,
)
from app.modules.identity.domain.errors import DuplicateEmailConflictError
from app.modules.identity.domain.repositories import (
    RoleRepository,
    SessionRepository,
    UserRepository,
)
from app.modules.identity.infrastructure.persistence.models import (
    RoleModel,
    SessionModel,
    UserModel,
)


class SqlAlchemyRoleRepository(RoleRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_roles(self) -> Sequence[Role]:
        roles = self._session.scalars(select(RoleModel).order_by(RoleModel.name.asc())).all()
        return [
            Role(
                id=role.id,
                code=role.code,
                name=role.name,
                description=role.description,
                created_at=role.created_at,
            )
            for role in roles
        ]

    def find_by_id(self, role_id: UUID) -> Role | None:
        model = self._session.get(RoleModel, role_id)
        if model is None:
            return None
        return Role(
            id=model.id,
            code=model.code,
            name=model.name,
            description=model.description,
            created_at=model.created_at,
        )


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, user: User) -> User:
        model = UserModel(
            id=user.id,
            full_name=user.full_name,
            email=user.email,
            password_hash=user.password_hash,
            status=user.status.value,
            role_id=user.role_id,
        )
        self._session.add(model)
        try:
            self._session.flush()
        except IntegrityError:
            self._session.rollback()
            existing = self.find_by_email(user.email)
            if existing is not None:
                raise DuplicateEmailConflictError(f"El email {user.email} ya está registrado")
            raise
        self._session.refresh(model)
        return self._to_entity(model)

    def find_by_id(self, user_id: UUID) -> User | None:
        model = self._session.get(UserModel, user_id)
        return self._to_entity(model) if model else None

    def find_by_email(self, email: str) -> User | None:
        model = self._session.scalar(select(UserModel).where(UserModel.email == email))
        return self._to_entity(model) if model else None

    def list_all(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        status: UserStatus | None = None,
    ) -> Sequence[User]:
        stmt = select(UserModel)
        if status is not None:
            stmt = stmt.where(UserModel.status == status.value)
        stmt = stmt.order_by(UserModel.full_name.asc()).offset(offset).limit(limit)
        models = self._session.scalars(stmt).all()
        return [self._to_entity(m) for m in models]

    def update(self, user: User) -> User:
        stmt = (
            update(UserModel)
            .where(UserModel.id == user.id)
            .values(
                full_name=user.full_name,
                email=user.email,
                password_hash=user.password_hash,
                status=user.status.value,
                role_id=user.role_id,
            )
            .returning(UserModel)
        )
        result = self._session.execute(stmt)
        self._session.flush()
        updated_model = result.scalar_one()
        return self._to_entity(updated_model)

    @staticmethod
    def _to_entity(model: UserModel) -> User:
        return User(
            id=model.id,
            full_name=model.full_name,
            email=model.email,
            password_hash=model.password_hash,
            status=UserStatus(model.status),
            role_id=model.role_id,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )


class SqlAlchemySessionRepository(SessionRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, session_entity: SessionEntity) -> SessionEntity:
        now = datetime.now(timezone.utc)
        model = SessionModel(
            id=session_entity.id,
            user_id=session_entity.user_id,
            started_at=now,
            ended_at=None,
            is_active=True,
        )
        self._session.add(model)
        self._session.flush()
        self._session.refresh(model)
        return self._to_entity(model)

    def find_by_id(self, session_id: UUID) -> SessionEntity | None:
        model = self._session.get(SessionModel, session_id)
        return self._to_entity(model) if model else None

    def find_active_by_user_id(self, user_id: UUID) -> Sequence[SessionEntity]:
        models = self._session.scalars(
            select(SessionModel)
            .where(SessionModel.user_id == user_id, SessionModel.is_active.is_(True))
            .order_by(SessionModel.started_at.desc())
        ).all()
        return [self._to_entity(m) for m in models]

    def end_session(self, session_id: UUID) -> SessionEntity | None:
        model = self._session.get(SessionModel, session_id)
        if model is None:
            return None
        model.is_active = False
        model.ended_at = datetime.now(timezone.utc)
        self._session.flush()
        self._session.refresh(model)
        return self._to_entity(model)

    @staticmethod
    def _to_entity(model: SessionModel) -> SessionEntity:
        return SessionEntity(
            id=model.id,
            user_id=model.user_id,
            started_at=model.started_at,
            ended_at=model.ended_at,
            is_active=model.is_active,
        )
