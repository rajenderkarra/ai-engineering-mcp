# Logging Architecture

```mermaid
flowchart LR
    Config[Environment Config] --> Logger[Central Logger]
    Logger --> Console[Console]
    Logger --> File[Rotating JSON Log]
    LLM[LLM Logger] --> Logger
    Tool[Tool Logger] --> Logger
    MCP[MCP Logger] --> Logger
    Sanitizer[Sanitizer] --> LLM
    Sanitizer --> Tool
    Sanitizer --> MCP
```
