from app.shared.errors import OLIAuthenticationError, OLIConflictError, OLINotFoundError


class DuplicateEmailError(OLIConflictError):
    """Raised when a user email is already registered."""


class RoleNotFoundError(OLINotFoundError):
    """Raised when the selected role does not exist."""


class InvalidCredentialsError(OLIAuthenticationError):
    """Raised when the login credentials are invalid."""


class InactiveUserError(OLIAuthenticationError):
    """Raised when a non-active user tries to authenticate."""


class SessionNotFoundError(OLINotFoundError):
    """Raised when a session cannot be found."""


class UserNotFoundError(OLINotFoundError):
    """Raised when a user cannot be found."""
