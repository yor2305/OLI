class OLIApplicationError(ValueError):
    """Base application error for OLI use cases."""


class OLINotFoundError(OLIApplicationError):
    """Raised when an application resource does not exist."""


class OLIConflictError(OLIApplicationError):
    """Raised when an application command conflicts with current state."""


class OLIValidationError(OLIApplicationError):
    """Raised when application input violates domain rules."""


class OLIAuthenticationError(OLIApplicationError):
    """Raised when authentication cannot be completed."""


class OLIAuthorizationError(OLIApplicationError):
    """Raised when an authenticated user lacks permission."""
