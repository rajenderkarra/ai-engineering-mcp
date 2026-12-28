from mcp_engineering.observability.logger import get_logger
from mcp_engineering.observability.sanitization import sanitize


def log_mcp_event(
    event_type: str,
    message: str,
    *,
    status: str = "SUCCESS",
    component: str = "mcp",
    details: dict | None = None,
) -> None:
    logger = get_logger("mcp.protocol")
    extra = {
        "event_type": event_type,
        "component": component,
        "status": status,
    }
    if details is not None:
        extra["details"] = sanitize(details)
    if status == "FAILURE":
        logger.error(message, extra=extra)
    else:
        logger.info(message, extra=extra)
