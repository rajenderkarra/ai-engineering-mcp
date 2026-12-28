import os
from dataclasses import dataclass

from dotenv import load_dotenv

from mcp_engineering.core.exceptions import ConfigurationError


def _bool_env(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    normalized = value.strip().lower()
    if normalized not in {"true", "false", "1", "0", "yes", "no"}:
        raise ConfigurationError(f"{name} must be a boolean value")
    return normalized in {"true", "1", "yes"}


@dataclass(frozen=True)
class LoggingConfig:
    level: str = "INFO"
    format: str = "json"
    file: str = "logs/application.log"
    console: bool = True
    file_enabled: bool = True
    log_llm_requests: bool = True
    log_llm_responses: bool = True
    log_tool_requests: bool = True
    log_tool_responses: bool = True


@dataclass(frozen=True)
class GroqConfig:
    api_key: str
    model_id: str
    base_url: str


@dataclass(frozen=True)
class MCPConfig:
    transport: str
    startup_timeout: int


@dataclass(frozen=True)
class ProjectConfig:
    llm_provider: str
    groq: GroqConfig | None
    mcp: MCPConfig
    logging: LoggingConfig


def load_config(*, require_groq_key: bool = False) -> ProjectConfig:
    load_dotenv()

    level = os.getenv("LOG_LEVEL", "INFO").upper()
    if level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
        raise ConfigurationError(
            "LOG_LEVEL must be DEBUG, INFO, WARNING, ERROR, or CRITICAL"
        )

    log_format = os.getenv("LOG_FORMAT", "json").lower()
    if log_format not in {"json", "text"}:
        raise ConfigurationError("LOG_FORMAT must be json or text")

    transport = os.getenv("MCP_TRANSPORT", "stdio").lower()
    if transport != "stdio":
        raise ConfigurationError("MCP_TRANSPORT is currently supported only as stdio")

    try:
        startup_timeout = int(os.getenv("MCP_SERVER_STARTUP_TIMEOUT", "120"))
    except ValueError as exc:
        raise ConfigurationError(
            "MCP_SERVER_STARTUP_TIMEOUT must be an integer"
        ) from exc
    if startup_timeout <= 0:
        raise ConfigurationError("MCP_SERVER_STARTUP_TIMEOUT must be greater than zero")

    provider = os.getenv("LLM_PROVIDER", "groq").lower()
    groq = None
    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY")
        if require_groq_key and not api_key:
            raise ConfigurationError("GROQ_API_KEY is required for Groq agent examples")
        groq = GroqConfig(
            api_key=api_key or "",
            model_id=os.getenv("GROQ_MODEL_ID", "openai/gpt-oss-120b"),
            base_url=os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1"),
        )

    return ProjectConfig(
        llm_provider=provider,
        groq=groq,
        mcp=MCPConfig(transport=transport, startup_timeout=startup_timeout),
        logging=LoggingConfig(
            level=level,
            format=log_format,
            file=os.getenv("LOG_FILE", "logs/application.log"),
            console=_bool_env("LOG_TO_CONSOLE", True),
            file_enabled=_bool_env("LOG_TO_FILE", True),
            log_llm_requests=_bool_env("LOG_LLM_REQUESTS", True),
            log_llm_responses=_bool_env("LOG_LLM_RESPONSES", True),
            log_tool_requests=_bool_env("LOG_TOOL_REQUESTS", True),
            log_tool_responses=_bool_env("LOG_TOOL_RESPONSES", True),
        ),
    )
