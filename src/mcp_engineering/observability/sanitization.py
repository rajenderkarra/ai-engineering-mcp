import re
from typing import Any

SENSITIVE_KEYS = {
    "api_key",
    "apikey",
    "authorization",
    "password",
    "secret",
    "token",
    "access_token",
    "refresh_token",
}

_MAX_VALUE_LENGTH = 4000
_BEARER_RE = re.compile(r"(?i)(bearer\s+[A-Za-z0-9._~-]+)")


def sanitize(value: Any, max_length: int = _MAX_VALUE_LENGTH) -> Any:
    if isinstance(value, dict):
        return {
            str(key): "[REDACTED]"
            if str(key).lower().replace("-", "_") in SENSITIVE_KEYS
            else sanitize(item, max_length)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [sanitize(item, max_length) for item in value[:100]]
    if isinstance(value, tuple):
        return [sanitize(item, max_length) for item in value[:100]]
    if isinstance(value, str):
        text = _BEARER_RE.sub("Bearer [REDACTED]", value)
        if len(text) > max_length:
            return text[:max_length] + "...[TRUNCATED]"
        return text
    return value
