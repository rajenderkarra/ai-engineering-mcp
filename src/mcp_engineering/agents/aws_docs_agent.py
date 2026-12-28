import shutil
import time

from mcp import stdio_client
from strands import Agent
from strands.models.openai import OpenAIModel
from strands.tools.mcp import MCPClient

from mcp_engineering.core.config import GroqConfig, MCPConfig
from mcp_engineering.core.exceptions import MissingExecutableError
from mcp_engineering.mcp_clients.client_factory import (
    aws_documentation_server_parameters,
)
from mcp_engineering.observability.llm_logger import log_llm_call
from mcp_engineering.observability.mcp_logger import log_mcp_event


def create_groq_model(config: GroqConfig) -> OpenAIModel:
    if not config.api_key:
        raise ValueError("GROQ_API_KEY is required")
    return OpenAIModel(
        client_args={
            "api_key": config.api_key,
            "base_url": config.base_url,
            "max_retries": 5,
        },
        model_id=config.model_id,
        params={"extra_body": {"include_reasoning": False}},
    )


def run_aws_docs_agent(
    groq_config: GroqConfig,
    mcp_config: MCPConfig,
    query: str,
) -> str:
    if shutil.which("uvx") is None:
        raise MissingExecutableError(
            "`uvx` was not found. Install uv, for example: pip install uv"
        )
    model = create_groq_model(groq_config)
    server_parameters = aws_documentation_server_parameters()
    mcp_client = MCPClient(
        lambda: stdio_client(server_parameters),
        startup_timeout=mcp_config.startup_timeout,
    )
    started = time.perf_counter()
    try:
        with mcp_client:
            tools = mcp_client.list_tools_sync()
            tool_names = [tool.tool_name for tool in tools]
            agent = Agent(
                model=model,
                tools=tools,
                system_prompt=(
                    "Answer AWS questions using the documentation tools. "
                    "Include documentation URLs in the response when available."
                ),
            )
            response = log_llm_call(
                "groq",
                groq_config.model_id,
                query,
                lambda: agent(query),
                system_prompt="Use AWS documentation tools and cite URLs.",
            )
            duration_ms = round((time.perf_counter() - started) * 1000, 2)
            log_mcp_event(
                "AGENT_EXECUTION",
                "AWS documentation agent execution completed",
                details={
                    "query": query,
                    "tools": tool_names,
                    "duration_ms": duration_ms,
                },
            )
            return str(response)
    except Exception as exc:
        duration_ms = round((time.perf_counter() - started) * 1000, 2)
        log_mcp_event(
            "AGENT_EXECUTION",
            "AWS documentation agent execution failed",
            status="FAILURE",
            details={"query": query, "duration_ms": duration_ms, "error": str(exc)},
        )
        raise
