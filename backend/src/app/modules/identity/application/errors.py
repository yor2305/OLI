class DuplicateEmailError(ValueError):
    """Raised when a user email is already registered."""


class RoleNotFoundError(ValueError):
    """Raised when the selected role does not exist."""


class InvalidCredentialsError(ValueError):
    """Raised when the login credentials are invalid."""


class InactiveUserError(ValueError):
    """Raised when a non-active user tries to authenticate."""


class SessionNotFoundError(ValueError):
    """Raised when a session cannot be found."""


class UserNotFoundError(ValueError):
    """Raised when a user cannot be found."""
