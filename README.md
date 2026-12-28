# AI Engineering MCP

Production-oriented examples for learning the Model Context Protocol (MCP),
from a minimal stdio server to Strands Agents using dynamically discovered MCP tools.

## Why MCP?

MCP provides a standard JSON-RPC interface for tools, resources, prompts, and
client roots. A host application can use MCP servers through a client without
each integration implementing a custom protocol.

## MCP Core Concepts

- **Host:** the application that manages users and model interactions.
- **Client:** the protocol participant that connects to one or more servers.
- **Server:** exposes tools, resources, resource templates, and prompts.
- **Tool:** an action the model or application can invoke.
- **Resource:** application data available through a URI.
- **Resource template:** a URI pattern such as `greeting://{name}`.
- **Prompt:** a reusable prompt template.
- **Roots:** directories or URIs the client shares with a server.
- **Transport:** stdio is used by all examples in this repository.
- **JSON-RPC:** the framed message protocol used for MCP requests and responses.

## Repository Structure

```text
src/mcp_engineering/
  core/             Environment configuration and exceptions
  observability/    Structured logging and sanitization
  mcp_servers/      Local FastMCP weather server
  mcp_clients/      Stdio session and server factories
  agents/           Strands local and AWS docs agents
examples/           Independently runnable demonstrations
tests/              Unit and integration tests
architecture/       Mermaid architecture diagrams
```

## Installation

Python 3.11+ is required.

```bash
uv sync --all-groups
cp .env.example .env
```

Set `GROQ_API_KEY` to run agent examples. MCP fundamentals do not require it.

## Running Examples

MCP fundamentals:

```bash
uv run python examples/mcp_basics/client.py
```

Local Weather + Strands + Groq:

```bash
uv run python examples/strands_local_mcp/main.py
```

AWS Documentation + Strands + Groq:

```bash
pip install uv
uv run python examples/strands_aws_docs_mcp/main.py
```

The AWS server is launched with `uvx awslabs.aws-documentation-mcp-server@latest`.
Public documentation queries do not require AWS credentials.

## MCP Request Flow

1. The client starts the server process over stdio.
2. The client initializes the MCP protocol session.
3. The client discovers tools, resources, templates, and prompts.
4. The client reads data or invokes tools through JSON-RPC.
5. The client closes the session and subprocess cleanly.

## Logging

Logging is centralized in `src/mcp_engineering/observability/`. Structured JSON records
capture MCP events, tool calls, LLM calls, durations, status, and sanitized
payloads. Configure behavior through `LOG_*` variables in `.env`.

MCP stdio servers must not write application logs to stdout. Server logging is
directed to stderr or `logs/application.log`.

## Testing

```bash
uv run pytest
uv run pytest --cov=mcp --cov-report=term-missing
uv run ruff check .
```

Live Groq and AWS MCP tests are not enabled in the default test suite.

## Troubleshooting

| Problem | Resolution |
|---|---|
| `GROQ_API_KEY is required` | Set the key in `.env`. |
| `uvx` not found | Install uv with `pip install uv`. |
| MCP server does not start | Verify MCP 1.x is installed and Python 3.11+ is active. |
| JSON protocol is polluted | Run server through stdio only and keep application logs off stdout. |
| Tool is not invoked | Improve the tool docstring and ask a query matching it. |

## Design Decisions

- MCP remains constrained to the 1.x API line (`>=1.23,<2`).
- Application modules use `mcp_engineering` rather than `mcp` so the reusable
  package cannot shadow the third-party MCP SDK.
- The local server is intentionally deterministic.
- Strands receives tools dynamically from MCP; the agent source has no hardcoded tool definitions.
- Native `logging` and rotating file handlers avoid introducing an unrelated logging framework.
- External provider calls are excluded from default tests.

## References

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Python MCP SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Strands Agents](https://strandsagents.com/)
- [AWS Labs MCP servers](https://github.com/awslabs/mcp)
