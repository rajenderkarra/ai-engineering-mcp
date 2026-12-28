from mcp_engineering.agents.local_mcp_agent import run_local_mcp_agent
from mcp_engineering.core.config import load_config
from mcp_engineering.mcp_servers.server_factory import local_weather_server_parameters


def main() -> None:
    config = load_config(require_groq_key=True)
    if config.groq is None:
        raise SystemExit("Groq configuration is unavailable.")
    query = (
        "I'm flying from Bangalore to London tomorrow. "
        "What's the weather like in both cities?"
    )
    print(
        run_local_mcp_agent(
            config.groq,
            local_weather_server_parameters(),
            query,
        )
    )


if __name__ == "__main__":
    main()
