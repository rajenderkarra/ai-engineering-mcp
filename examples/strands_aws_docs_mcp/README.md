# Strands + AWS Documentation MCP

Starts `awslabs.aws-documentation-mcp-server@latest` with `uvx`, discovers tools,
and gives them to a Groq-backed Strands Agent.

```bash
pip install uv
cp .env.example .env
# Set GROQ_API_KEY
uv run python examples/strands_aws_docs_mcp/main.py
```

Public AWS documentation queries do not require AWS credentials.
