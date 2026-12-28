# Strands + Local MCP Server

Discovers tools dynamically from the local Weather MCP server and passes them to
a Groq-backed Strands Agent.

```bash
cp .env.example .env
# Set GROQ_API_KEY
uv run python examples/strands_local_mcp/main.py
```
