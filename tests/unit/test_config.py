import pytest

from mcp_engineering.core.config import load_config
from mcp_engineering.core.exceptions import ConfigurationError


def test_load_config_defaults(monkeypatch):
    for name in ["GROQ_API_KEY", "GROQ_MODEL_ID", "GROQ_BASE_URL", "LOG_LEVEL"]:
        monkeypatch.delenv(name, raising=False)
    config = load_config()
    assert config.llm_provider == "groq"
    assert config.groq.model_id == "openai/gpt-oss-120b"
    assert config.logging.level == "INFO"


def test_missing_groq_key(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    with pytest.raises(ConfigurationError, match="GROQ_API_KEY"):
        load_config(require_groq_key=True)


def test_invalid_startup_timeout(monkeypatch):
    monkeypatch.setenv("MCP_SERVER_STARTUP_TIMEOUT", "not-an-int")
    with pytest.raises(ConfigurationError, match="integer"):
        load_config()
