# MCP Architecture Overview

```mermaid
flowchart LR
    Host[MCP Host] --> Client[MCP Client]
    Client -->|stdio / JSON-RPC| Server[MCP Server]
    Server --> Tools[Tools]
    Server --> Resources[Resources]
    Server --> Prompts[Prompts]
    Client --> Roots[Client Roots]
```
