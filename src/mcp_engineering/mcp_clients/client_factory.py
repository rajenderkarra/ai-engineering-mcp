from mcp import StdioServerParameters

from mcp_engineering.core.exceptions import MissingExecutableError


def aws_documentation_server_parameters(
    uvx_command: str = "uvx",
) -> StdioServerParameters:
    import os
    import shutil

    resolved = shutil.which(uvx_command)
    if resolved is None:
        raise MissingExecutableError(
            "`uvx` was not found. Install uv, for example: pip install uv"
        )
    return StdioServerParameters(
        command=resolved,
        args=["awslabs.aws-documentation-mcp-server@latest"],
        env={**os.environ, "FASTMCP_LOG_LEVEL": "ERROR"},
    )
