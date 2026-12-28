from pathlib import Path

from mcp_engineering.core.config import LoggingConfig
from mcp_engineering.observability.logger import configure_logger
from mcp_engineering.observability.sanitization import sanitize
from mcp_engineering.observability.tool_logger import log_tool_call


def test_configure_logger_no_duplicate_handlers(tmp_path: Path):
    logger = configure_logger(
        "test.duplicate",
        LoggingConfig(file=str(tmp_path / "test.log"), console=False),
    )
    configure_logger(
        "test.duplicate",
        LoggingConfig(file=str(tmp_path / "test.log"), console=False),
    )
    assert len(logger.handlers) == 1


def test_structured_tool_logging(tmp_path: Path, caplog):
    configure_logger(
        "mcp.tool",
        LoggingConfig(
            level="INFO",
            file=str(tmp_path / "test.log"),
            console=False,
            format="json",
        ),
    )
    result = log_tool_call(
        "get_weather",
        {"city": "London", "api_key": "secret"},
        lambda: "Weather in London",
    )
    assert result == "Weather in London"
    assert sanitize({"token": "abc"})["token"] == "[REDACTED]"
