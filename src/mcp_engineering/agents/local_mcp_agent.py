import time

from mcp import StdioServerParameters, stdio_client
from strands import Agent
from strands.models.openai import OpenAIModel
from strands.tools.mcp import MCPClient

from mcp_engineering.core.config import GroqConfig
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


def run_local_mcp_agent(
    groq_config: GroqConfig,
    server_parameters: StdioServerParameters,
    query: str,
) -> str:
    model = create_groq_model(groq_config)
    mcp_client = MCPClient(
        lambda: stdio_client(server_parameters),
    )
    started = time.perf_counter()
    try:
        with mcp_client:
            tools = mcp_client.list_tools_sync()
            tool_names = [tool.tool_name for tool in tools]
            log_mcp_event(
                "MCP_TOOL_DISCOVERY",
                "Local MCP tools discovered",
                details={"tools": tool_names},
            )
            agent = Agent(model=model, tools=tools)
            response = log_llm_call(
                "groq",
                groq_config.model_id,
                query,
                lambda: agent(query),
            )
            duration_ms = round((time.perf_counter() - started) * 1000, 2)
            log_mcp_event(
                "AGENT_EXECUTION",
                "Local MCP agent execution completed",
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
            "Local MCP agent execution failed",
            status="FAILURE",
            details={"query": query, "duration_ms": duration_ms, "error": str(exc)},
        )
        raise
