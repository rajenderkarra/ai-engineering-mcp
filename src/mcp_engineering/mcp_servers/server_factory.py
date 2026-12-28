import sys
from pathlib import Path

from mcp import StdioServerParameters


def repository_root() -> Path:
    return Path(__file__).resolve().parents[3]


def local_weather_server_parameters() -> StdioServerParameters:
    server_path = (
        repository_root()
        / "src"
        / "mcp_engineering"
        / "mcp_servers"
        / "weather_server.py"
    )
    return StdioServerParameters(command=sys.executable, args=[str(server_path)])
