from app.shared.errors import OLINotFoundError


class MCPNotFoundError(OLINotFoundError):
    """Raised when requested MCP does not exist."""
