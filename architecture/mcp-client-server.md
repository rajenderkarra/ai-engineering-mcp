# MCP Client-Server Communication

```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    C->>S: initialize
    S-->>C: protocol capabilities
    C->>S: tools/list
    C->>S: resources/list
    C->>S: prompts/list
    C->>S: tools/call
    S-->>C: tool result
    C->>S: close
```
