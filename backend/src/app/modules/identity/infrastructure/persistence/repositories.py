from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.identity.domain.entities import Role
from app.modules.identity.domain.repositories import RoleRepository
from app.modules.identity.infrastructure.persistence.models import RoleModel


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
