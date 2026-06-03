from app.shared.errors import (
    OLIAuthenticationError,
    OLIAuthorizationError,
    OLIConflictError,
    OLINotFoundError,
)


class DuplicateEmailError(OLIConflictError):
    """Raised when a user email is already registered."""


class RoleNotFoundError(OLINotFoundError):
    """Raised when the selected role does not exist."""


class InvalidCredentialsError(OLIAuthenticationError):
    """Raised when the login credentials are invalid."""


class InactiveUserError(OLIAuthorizationError):
    """Raised when a non-active user tries to authenticate (credentials valid, access denied)."""


class UserRegistrationRoleError(OLIAuthorizationError):
    """Raised when self-registration attempts to assign a privileged role."""


class SessionNotFoundError(OLINotFoundError):
    """Raised when a session cannot be found."""


class UserNotFoundError(OLINotFoundError):
    """Raised when a user cannot be found."""
