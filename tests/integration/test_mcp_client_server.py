
import pytest

from mcp_engineering.mcp_clients.local_client import mcp_session
from mcp_engineering.mcp_servers.server_factory import local_weather_server_parameters


@pytest.mark.asyncio
async def test_local_protocol_operations():
    async with mcp_session(local_weather_server_parameters()) as session:
        tools = await session.list_tools()
        resources = await session.list_resources()
        templates = await session.list_resource_templates()
        prompts = await session.list_prompts()

        assert "get_weather" in {tool.name for tool in tools.tools}
        assert "courses://directory" in {
            str(resource.uri) for resource in resources.resources
        }
        assert templates.resourceTemplates
        assert "weather_report" in {prompt.name for prompt in prompts.prompts}

        weather = await session.call_tool("get_weather", {"city": "London"})
        assert "15°C" in weather.content[0].text

        greeting = await session.read_resource("greeting://Developer")
        assert "Hello, Developer" in greeting.contents[0].text
