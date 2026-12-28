import time
from collections.abc import Callable
from typing import Any, TypeVar

from mcp_engineering.observability.logger import get_logger
from mcp_engineering.observability.sanitization import sanitize

T = TypeVar("T")


def log_llm_call(
    provider: str,
    model_id: str,
    user_message: str,
    operation: Callable[[], T],
    *,
    system_prompt: str | None = None,
    parameters: dict[str, Any] | None = None,
) -> T:
    logger = get_logger("mcp.llm")
    started = time.perf_counter()
    try:
        response = operation()
        duration_ms = round((time.perf_counter() - started) * 1000, 2)
        logger.info(
            "LLM request completed",
            extra={
                "event_type": "LLM_RESPONSE",
                "component": "llm",
                "status": "SUCCESS",
                "duration_ms": duration_ms,
                "request": sanitize(
                    {
                        "provider": provider,
                        "model_id": model_id,
                        "system_prompt": system_prompt,
                        "user_message": user_message,
                        "parameters": parameters or {},
                    }
                ),
                "response": sanitize({"content": str(response)}),
            },
        )
        return response
    except Exception as exc:
        duration_ms = round((time.perf_counter() - started) * 1000, 2)
        logger.error(
            "LLM request failed",
            extra={
                "event_type": "LLM_REQUEST",
                "component": "llm",
                "status": "FAILURE",
                "duration_ms": duration_ms,
                "request": sanitize(
                    {
                        "provider": provider,
                        "model_id": model_id,
                        "user_message": user_message,
                    }
                ),
                "details": sanitize({"error": str(exc)}),
            },
            exc_info=True,
        )
        raise
