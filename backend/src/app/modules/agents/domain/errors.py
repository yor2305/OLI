"""Domain-level errors for Agents bounded context."""
from app.shared.errors import OLINotFoundError


class AgentNotFoundError(OLINotFoundError):
    """Raised when requested agent does not exist."""
