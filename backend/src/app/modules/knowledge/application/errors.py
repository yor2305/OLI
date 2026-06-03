from app.shared.errors import OLINotFoundError


class MCPNotFoundByUserError(OLINotFoundError):
    """Raised when a requested MCP does not exist."""
