from mcp_engineering.agents.aws_docs_agent import run_aws_docs_agent
from mcp_engineering.core.config import load_config


def main() -> None:
    config = load_config(require_groq_key=True)
    if config.groq is None:
        raise SystemExit("Groq configuration is unavailable.")
    query = "What is AWS Lambda, and what is the maximum timeout for a Lambda function?"
    print(run_aws_docs_agent(config.groq, config.mcp, query))


if __name__ == "__main__":
    main()
