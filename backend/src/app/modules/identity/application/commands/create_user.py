from app.modules.identity.application.dto.user_dto import CreateUserDTO, UserDTO
from app.modules.identity.application.errors import DuplicateEmailError, RoleNotFoundError
from app.modules.identity.domain.entities import User, UserStatus
from app.modules.identity.domain.errors import DuplicateEmailConflictError
from app.modules.identity.domain.repositories import RoleRepository, UserRepository
from app.shared.security import pwd_context


class CreateUserUseCase:
    def __init__(self, user_repository: UserRepository, role_repository: RoleRepository) -> None:
        self._user_repository = user_repository
        self._role_repository = role_repository

    def execute(self, dto: CreateUserDTO) -> UserDTO:
        email = dto.email.strip().lower()
        existing = self._user_repository.find_by_email(email)
        if existing is not None:
            raise DuplicateEmailError(f"El email {email} ya está registrado")

        role = self._role_repository.find_by_id(dto.role_id)
        if role is None:
            raise RoleNotFoundError("Rol no encontrado")

        hashed = pwd_context.hash(dto.password)
        user = User(
            full_name=dto.full_name,
            email=email,
            password_hash=hashed,
            status=UserStatus.ACTIVE,
            role_id=dto.role_id,
        )
        try:
            created = self._user_repository.create(user)
        except DuplicateEmailConflictError as e:
            raise DuplicateEmailError(str(e)) from e
        return UserDTO.from_entity(created)
