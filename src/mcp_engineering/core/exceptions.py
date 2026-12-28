class MCPProjectError(Exception):
    """Base exception for application errors."""


class ConfigurationError(MCPProjectError):
    """Required configuration is missing or invalid."""


class MCPConnectionError(MCPProjectError):
    """The MCP client could not connect or initialize a server."""


class MCPToolError(MCPProjectError):
    """An MCP tool invocation failed."""


class MissingExecutableError(MCPProjectError):
    """A required executable was not found."""
