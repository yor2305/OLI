from app.shared.errors import OLINotFoundError


class AgentNotFoundByUserError(OLINotFoundError):
    """Raised when a requested agent does not exist from the user perspective."""
