# Strands MCP Integrations

```mermaid
flowchart LR
    Query[User Query] --> Agent[Strands Agent]
    Agent --> Model[Groq OpenAIModel]
    Agent --> MCP[MCPClient]
    MCP -->|stdio| Local[Local Weather Server]
    MCP -->|stdio / uvx| AWS[AWS Docs MCP Server]
    Agent --> Answer[Answer]
```
