import time
from collections.abc import Callable
from typing import Any, TypeVar

from mcp_engineering.observability.logger import get_logger
from mcp_engineering.observability.sanitization import sanitize

T = TypeVar("T")


def log_tool_call(
    tool_name: str,
    arguments: dict[str, Any],
    operation: Callable[[], T],
) -> T:
    logger = get_logger("mcp.tool")
    started = time.perf_counter()
    try:
        result = operation()
        duration_ms = round((time.perf_counter() - started) * 1000, 2)
        logger.info(
            "MCP tool call completed",
            extra={
                "event_type": "MCP_TOOL_CALL",
                "component": "mcp_client",
                "tool_name": tool_name,
                "request": sanitize(arguments),
                "response": sanitize({"result": str(result)}),
                "duration_ms": duration_ms,
                "status": "SUCCESS",
            },
        )
        return result
    except Exception as exc:
        duration_ms = round((time.perf_counter() - started) * 1000, 2)
        logger.error(
            "MCP tool call failed",
            extra={
                "event_type": "MCP_TOOL_CALL",
                "component": "mcp_client",
                "tool_name": tool_name,
                "request": sanitize(arguments),
                "duration_ms": duration_ms,
                "status": "FAILURE",
                "details": sanitize({"error": str(exc)}),
            },
            exc_info=True,
        )
        raise
