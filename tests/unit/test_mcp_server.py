import json

from mcp_engineering.mcp_servers.weather_server import (
    course_directory,
    generate_study_plan,
    get_greeting,
    get_weather,
    weather_report,
)


def test_supported_weather():
    assert "London" in get_weather("London")
    assert "15°C" in get_weather("London")


def test_unsupported_weather():
    assert "no weather data" in get_weather("Berlin")


def test_greeting_resource():
    assert (
        get_greeting("Developer") == "Hello, Developer! Welcome to the WeatherServer."
    )


def test_courses_resource_is_json():
    courses = json.loads(course_directory())
    assert courses[0]["course"] == "Machine Learning"


def test_weather_prompt():
    assert "Tokyo" in weather_report("Tokyo")
    assert "humidity" in weather_report("Tokyo")


def test_study_plan_prompt():
    prompt = generate_study_plan("Machine Learning", "2026-05-10")
    assert "Machine Learning" in prompt
    assert "2026-05-10" in prompt
