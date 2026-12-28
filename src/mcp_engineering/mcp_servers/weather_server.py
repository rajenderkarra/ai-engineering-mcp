import json

from mcp.server.fastmcp import Context, FastMCP

from mcp_engineering.observability.mcp_logger import log_mcp_event

mcp = FastMCP("WeatherServer", log_level="WARNING")

WEATHER = {
    "london": "15°C, cloudy",
    "paris": "18°C, sunny",
    "tokyo": "22°C, humid",
    "new york": "12°C, windy",
    "bangalore": "26°C, pleasant with light showers",
}

COURSES = [
    {"course": "Machine Learning", "instructor": "Dr. Rao", "weeks": 12},
    {"course": "Agentic AI on AWS", "instructor": "Shivank Agrawal", "weeks": 8},
    {"course": "Data Engineering", "instructor": "Ms. Iyer", "weeks": 10},
]


@mcp.tool()
def get_weather(city: str) -> str:
    """Get the current weather for a supported city."""
    result = WEATHER.get(city.lower())
    if result:
        log_mcp_event(
            "MCP_TOOL_CALL", "Weather tool returned data", details={"city": city}
        )
        return f"Weather in {city}: {result}"
    log_mcp_event(
        "MCP_TOOL_CALL",
        "Weather tool has no data for city",
        status="FAILURE",
        details={"city": city},
    )
    return f"Sorry, no weather data available for '{city}'."


@mcp.tool()
async def list_client_roots(ctx: Context) -> str:
    """List workspace roots shared by the connected MCP client."""
    result = await ctx.session.list_roots()
    if not result.roots:
        return "The client did not share any roots."
    return "\n".join(f"{root.name}: {root.uri}" for root in result.roots)


@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Return a personalized greeting."""
    return f"Hello, {name}! Welcome to the WeatherServer."


@mcp.resource(
    "courses://directory",
    name="courseDirectory",
    title="Course Directory",
    description="List of courses and instructors in a program",
    mime_type="application/json",
)
def course_directory() -> str:
    """Return the course directory as JSON."""
    return json.dumps(COURSES, indent=2)


@mcp.prompt()
def weather_report(city: str) -> str:
    """Generate a prompt asking for a detailed weather report."""
    return (
        f"Please provide a detailed weather report for {city}, including "
        "temperature, humidity, and forecast."
    )


@mcp.prompt(title="Generate Study Plan")
def generate_study_plan(course: str, exam_date: str) -> str:
    """Create a personalized study plan."""
    return (
        f"Create a week-by-week study plan for the course '{course}'. "
        f"The exam is on {exam_date}. Include revision weeks, practice tests, "
        "and one concrete goal per week."
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
