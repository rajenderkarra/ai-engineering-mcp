import asyncio
from pathlib import Path

import mcp.types as types

from mcp_engineering.mcp_clients.local_client import mcp_session
from mcp_engineering.mcp_servers.server_factory import local_weather_server_parameters


async def roots_callback(context) -> types.ListRootsResult:
    root = Path(__file__).resolve().parents[2]
    return types.ListRootsResult(
        roots=[types.Root(uri=root.as_uri(), name="AI Engineering MCP workspace")]
    )


async def main() -> None:
    parameters = local_weather_server_parameters()
    async with mcp_session(parameters, roots_callback=roots_callback) as session:
        tools = await session.list_tools()
        print("=== Available Tools ===")
        for tool in tools.tools:
            print(f"  - {tool.name}: {tool.description}")

        resources = await session.list_resources()
        templates = await session.list_resource_templates()
        print("\n=== Available Resources ===")
        for resource in resources.resources:
            print(f"  - {resource.uri}: {resource.description}")
        for template in templates.resourceTemplates:
            print(f"  - {template.uriTemplate}: {template.description}")

        prompts = await session.list_prompts()
        print("\n=== Available Prompts ===")
        for prompt in prompts.prompts:
            arguments = ", ".join(
                argument.name for argument in (prompt.arguments or [])
            )
            print(f"  - {prompt.name}({arguments}): {prompt.description}")

        weather = await session.call_tool("get_weather", {"city": "London"})
        print("\n=== Calling get_weather('London') ===")
        print(weather.content[0].text)

        greeting = await session.read_resource("greeting://Developer")
        print("\n=== Reading greeting://Developer ===")
        print(greeting.contents[0].text)

        courses = await session.read_resource("courses://directory")
        print("\n=== Reading courses://directory ===")
        print(courses.contents[0].text)

        prompt = await session.get_prompt("weather_report", {"city": "Tokyo"})
        print("\n=== Getting weather_report prompt ===")
        print(prompt.messages[0].content.text)

        roots = await session.call_tool("list_client_roots", {})
        print("\n=== Calling list_client_roots ===")
        print(roots.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
