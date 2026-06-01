from app.modules.identity.application.dto.session_dto import SessionDTO
from app.modules.identity.application.errors import InactiveUserError, InvalidCredentialsError
from app.modules.identity.domain.entities import Session, UserStatus
from app.modules.identity.domain.repositories import SessionRepository, UserRepository
from app.shared.security import pwd_context


class AuthenticateUserUseCase:
    def __init__(
        self,
        user_repository: UserRepository,
        session_repository: SessionRepository,
    ) -> None:
        self._user_repository = user_repository
        self._session_repository = session_repository

    def execute(self, email: str, password: str) -> SessionDTO:
        normalized_email = email.strip().lower()
        user = self._user_repository.find_by_email(normalized_email)
        if user is None:
            raise InvalidCredentialsError("Credenciales inválidas")

        if user.status is not UserStatus.ACTIVE:
            raise InactiveUserError("Usuario inactivo")

        if not pwd_context.verify(password, user.password_hash):
            raise InvalidCredentialsError("Credenciales inválidas")

        session = Session(user_id=user.id)
        created = self._session_repository.create(session)
        return SessionDTO.from_entity(created)
