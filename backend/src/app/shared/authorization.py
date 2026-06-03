from uuid import UUID

from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.orm import Session as DBSession

from app.modules.identity.domain.entities import User, UserStatus
from app.modules.identity.infrastructure.persistence.repositories import (
    SqlAlchemyRoleRepository,
    SqlAlchemySessionRepository,
    SqlAlchemyUserRepository,
)
from app.shared.db.session import get_db_session

# Roles con privilegio de supervisión sobre recursos de otros usuarios.
PRIVILEGED_ROLES: tuple[str, ...] = ("ADMIN", "TEACHER")


class AuthenticatedUser:
    def __init__(self, user: User, role_code: str) -> None:
        self.id = user.id
        self.full_name = user.full_name
        self.email = user.email
        self.status = user.status
        self.role_id = user.role_id
        self.role_code = role_code
        self.created_at = user.created_at
        self.updated_at = user.updated_at


async def get_session_id(
    x_session_id: str | None = Header(default=None, alias="x-session-id"),
) -> UUID | None:
    if x_session_id is None:
        return None
    try:
        return UUID(x_session_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Formato de sesión inválido",
        )


async def get_current_user(
    session_id: UUID | None = Depends(get_session_id),
    db: DBSession = Depends(get_db_session),
) -> AuthenticatedUser:
    if session_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Se requiere autenticación",
        )
    session_repo = SqlAlchemySessionRepository(db)
    session_entity = session_repo.find_by_id(session_id)
    if session_entity is None or not session_entity.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sesión inválida o expirada",
        )

    user_repo = SqlAlchemyUserRepository(db)
    user = user_repo.find_by_id(session_entity.user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario no encontrado",
        )
    if user.status != UserStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuario inactivo o bloqueado",
        )

    role_repo = SqlAlchemyRoleRepository(db)
    role = role_repo.find_by_id(user.role_id)
    role_code = role.code if role else "UNKNOWN"

    return AuthenticatedUser(user=user, role_code=role_code)


def require_role(*allowed_roles: str):
    async def _role_checker(
        current_user: AuthenticatedUser = Depends(get_current_user),
    ) -> AuthenticatedUser:
        if current_user.role_code not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Acceso denegado. Se requiere uno de los roles: {', '.join(allowed_roles)}",
            )
        return current_user
    return _role_checker


def ensure_owner_or_role(
    current_user: AuthenticatedUser,
    owner_id: UUID,
    *,
    allowed_roles: tuple[str, ...] = PRIVILEGED_ROLES,
    detail: str = "No tienes permiso para acceder a este recurso",
) -> None:
    """Autoriza acceso si el usuario es dueño del recurso o tiene un rol privilegiado.

    Centraliza la verificación de ownership que antes estaba duplicada en cada
    endpoint, permitiendo cubrir tanto path params como ownership verificado
    después de cargar el recurso (ej. detalle de ruta).
    """
    if current_user.role_code not in allowed_roles and current_user.id != owner_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=detail)
