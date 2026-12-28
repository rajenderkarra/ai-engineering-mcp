import json
from collections.abc import Callable
from contextlib import asynccontextmanager
from typing import Any

import mcp.types as types
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from mcp_engineering.core.exceptions import MCPConnectionError
from mcp_engineering.observability.mcp_logger import log_mcp_event


async def local_roots_callback(context: Any) -> types.ListRootsResult:
    return types.ListRootsResult(
        roots=[types.Root(uri=context.project_root.as_uri(), name="MCP workspace")]
    )


@asynccontextmanager
async def mcp_session(
    server_parameters: StdioServerParameters,
    *,
    roots_callback: Callable[[Any], Any] | None = None,
):
    try:
        async with stdio_client(server_parameters) as (read_stream, write_stream):
            log_mcp_event("MCP_CONNECTION", "MCP stdio connection established")
            async with ClientSession(
                read_stream,
                write_stream,
                list_roots_callback=roots_callback,
            ) as session:
                await session.initialize()
                log_mcp_event("MCP_INITIALIZE", "MCP protocol initialized")
                yield session
    except MCPConnectionError:
        raise
    except Exception as exc:
        log_mcp_event(
            "MCP_CONNECTION",
            "MCP connection or protocol operation failed",
            status="FAILURE",
            details={"error": str(exc)},
        )
        raise MCPConnectionError(
            "Could not connect to or initialize MCP server"
        ) from exc
    finally:
        log_mcp_event("MCP_CONNECTION_TERMINATED", "MCP stdio connection closed")


async def exercise_local_server(
    session: ClientSession,
    *,
    project_root,
) -> dict[str, Any]:
    tools = await session.list_tools()
    resources = await session.list_resources()
    templates = await session.list_resource_templates()
    prompts = await session.list_prompts()

    log_mcp_event(
        "MCP_TOOL_DISCOVERY",
        "MCP tools discovered",
        details={"tools": [t.name for t in tools.tools]},
    )
    log_mcp_event("MCP_RESOURCE_DISCOVERY", "MCP resources discovered")
    log_mcp_event(
        "MCP_PROMPT_DISCOVERY",
        "MCP prompts discovered",
        details={"prompts": [p.name for p in prompts.prompts]},
    )

    weather = await session.call_tool("get_weather", {"city": "London"})
    greeting = await session.read_resource("greeting://Developer")
    courses = await session.read_resource("courses://directory")
    weather_prompt = await session.get_prompt("weather_report", {"city": "Tokyo"})
    study_prompt = await session.get_prompt(
        "generate_study_plan",
        {"course": "Machine Learning", "exam_date": "2026-05-10"},
    )
    roots = await session.call_tool("list_client_roots", {})

    return {
        "tools": tools.tools,
        "resources": resources.resources,
        "templates": templates.resourceTemplates,
        "prompts": prompts.prompts,
        "weather": weather.content[0].text,
        "greeting": greeting.contents[0].text,
        "courses": json.loads(courses.contents[0].text),
        "weather_prompt": weather_prompt.messages[0].content.text,
        "study_prompt": study_prompt.messages[0].content.text,
        "roots": roots.content[0].text,
    }
