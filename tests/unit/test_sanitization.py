from mcp_engineering.observability.sanitization import sanitize


def test_sanitizes_sensitive_keys():
    value = {"api_key": "secret", "Authorization": "Bearer abc", "city": "London"}
    sanitized = sanitize(value)
    assert sanitized["api_key"] == "[REDACTED]"
    assert sanitized["city"] == "London"
    assert "abc" not in str(sanitize("Bearer abc"))
