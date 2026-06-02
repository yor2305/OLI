from collections.abc import Sequence
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.modules.identity.application.commands.authenticate_user import (
    AuthenticateUserUseCase,
)
from app.modules.identity.application.commands.create_user import CreateUserUseCase
from app.modules.identity.application.commands.end_session import EndSessionUseCase
from app.modules.identity.application.commands.update_user_status import UpdateUserStatusUseCase
from app.modules.identity.application.dto.role_dto import RoleDTO
from app.modules.identity.application.dto.user_dto import CreateUserDTO, UserDTO
from app.modules.identity.application.errors import (
    DuplicateEmailError,
    InactiveUserError,
    InvalidCredentialsError,
    RoleNotFoundError,
    SessionNotFoundError,
    UserNotFoundError,
)
from app.modules.identity.domain.entities import UserStatus
from app.modules.identity.application.queries.get_user import GetUserUseCase
from app.modules.identity.application.queries.list_active_sessions_by_user import (
    ListActiveSessionsByUserUseCase,
)
from app.modules.identity.application.queries.list_roles import ListRolesUseCase
from app.modules.identity.application.queries.list_users import ListUsersUseCase
from app.modules.identity.infrastructure.persistence.repositories import (
    SqlAlchemyRoleRepository,
    SqlAlchemySessionRepository,
    SqlAlchemyUserRepository,
)
from app.modules.identity.presentation.schemas import (
    CreateUserRequest,
    LoginRequest,
    ListUsersQuery,
    RoleResponse,
    SessionResponse,
    UpdateUserStatusRequest,
    UserResponse,
)
from app.shared.authorization import AuthenticatedUser, get_current_user, require_role
from app.shared.db.session import get_db_session

router = APIRouter(prefix="/identity", tags=["identity"])


def get_role_catalog_use_case(session: Session = Depends(get_db_session)) -> ListRolesUseCase:
    repository = SqlAlchemyRoleRepository(session)
    return ListRolesUseCase(repository)


def get_create_user_use_case(session: Session = Depends(get_db_session)) -> CreateUserUseCase:
    return CreateUserUseCase(
        SqlAlchemyUserRepository(session),
        SqlAlchemyRoleRepository(session),
    )


def get_list_users_use_case(session: Session = Depends(get_db_session)) -> ListUsersUseCase:
    return ListUsersUseCase(SqlAlchemyUserRepository(session))


def get_user_use_case(session: Session = Depends(get_db_session)) -> GetUserUseCase:
    return GetUserUseCase(SqlAlchemyUserRepository(session))


def get_update_user_status_use_case(
    session: Session = Depends(get_db_session),
) -> UpdateUserStatusUseCase:
    return UpdateUserStatusUseCase(SqlAlchemyUserRepository(session))


def get_authenticate_use_case(session: Session = Depends(get_db_session)) -> AuthenticateUserUseCase:
    return AuthenticateUserUseCase(
        SqlAlchemyUserRepository(session),
        SqlAlchemySessionRepository(session),
    )


def get_end_session_use_case(session: Session = Depends(get_db_session)) -> EndSessionUseCase:
    return EndSessionUseCase(SqlAlchemySessionRepository(session))


def get_list_active_sessions_by_user_use_case(
    session: Session = Depends(get_db_session),
) -> ListActiveSessionsByUserUseCase:
    return ListActiveSessionsByUserUseCase(SqlAlchemySessionRepository(session))


@router.get("/roles", response_model=list[RoleResponse])
def list_roles(use_case: ListRolesUseCase = Depends(get_role_catalog_use_case)) -> Sequence[RoleDTO]:
    return use_case.execute()


@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    request: CreateUserRequest,
    use_case: CreateUserUseCase = Depends(get_create_user_use_case),
) -> UserDTO:
    dto = CreateUserDTO(
        full_name=request.full_name,
        email=request.email,
        password=request.password,
        role_id=request.role_id,
    )
    try:
        return use_case.execute(dto)
    except DuplicateEmailError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except RoleNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get("/users", response_model=list[UserResponse])
def list_users(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    status: UserStatus | None = Query(default=None),
    use_case: ListUsersUseCase = Depends(get_list_users_use_case),
    _: AuthenticatedUser = Depends(require_role("ADMIN", "TEACHER")),
) -> Sequence[UserDTO]:
    query = ListUsersQuery(offset=offset, limit=limit, status=status)
    return use_case.execute(offset=query.offset, limit=query.limit, status=query.status)


@router.get("/users/me", response_model=UserResponse)
def get_current_user_profile(
    use_case: GetUserUseCase = Depends(get_user_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> UserDTO:
    return use_case.execute(current_user.id)


@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(
    user_id: UUID,
    use_case: GetUserUseCase = Depends(get_user_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> UserDTO:
    if current_user.role_code not in ("ADMIN", "TEACHER") and current_user.id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="No tienes permiso para ver este usuario")
    user = use_case.execute(user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return user


@router.patch("/users/{user_id}/status", response_model=UserResponse)
def update_user_status(
    user_id: UUID,
    request: UpdateUserStatusRequest,
    use_case: UpdateUserStatusUseCase = Depends(get_update_user_status_use_case),
    _: AuthenticatedUser = Depends(require_role("ADMIN")),
) -> UserDTO:
    try:
        return use_case.execute(user_id=user_id, status=request.status)
    except UserNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.get("/users/{user_id}/sessions/active", response_model=list[SessionResponse])
def list_active_sessions_by_user(
    user_id: UUID,
    use_case: ListActiveSessionsByUserUseCase = Depends(get_list_active_sessions_by_user_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> Sequence[SessionResponse]:
    if current_user.role_code not in ("ADMIN", "TEACHER") and current_user.id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="No tienes permiso para ver estas sesiones")
    return use_case.execute(user_id)


@router.post("/sessions", response_model=SessionResponse)
def login(
    request: LoginRequest,
    use_case: AuthenticateUserUseCase = Depends(get_authenticate_use_case),
) -> SessionResponse:
    try:
        return use_case.execute(email=request.email, password=request.password)
    except InvalidCredentialsError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
    except InactiveUserError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))


@router.post("/sessions/{session_id}/end", response_model=SessionResponse)
def end_session(
    session_id: UUID,
    use_case: EndSessionUseCase = Depends(get_end_session_use_case),
    current_user: AuthenticatedUser = Depends(get_current_user),
) -> SessionResponse:
    try:
        return use_case.execute(session_id)
    except SessionNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
