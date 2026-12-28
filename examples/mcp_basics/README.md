# MCP Basics

Demonstrates MCP tools, resources, resource templates, prompts, roots, and stdio.

```bash
uv run python examples/mcp_basics/client.py
```

The client starts [server.py](server.py) as a subprocess. stdout is reserved for
the MCP protocol in server process; application logs go to stderr and
`logs/application.log`.
