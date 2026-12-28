
import pytest

from mcp_engineering.agents.aws_docs_agent import run_aws_docs_agent
from mcp_engineering.core.config import GroqConfig, MCPConfig
from mcp_engineering.core.exceptions import MissingExecutableError


def test_missing_uvx_error(monkeypatch):
    monkeypatch.setattr("shutil.which", lambda name: None)
    with pytest.raises(MissingExecutableError, match="uvx"):
        run_aws_docs_agent(
            GroqConfig("test", "test-model", "https://example.com"),
            MCPConfig("stdio", 120),
            "What is Lambda?",
        )
