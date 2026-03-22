# SDK Quick Reference

Cheatsheet for the Claude Agent SDK. Keep this open while building.

---

## Installation

```bash
# Python
pip install claude-agent-sdk

# TypeScript
npm install @anthropic-ai/claude-agent-sdk
```

Requires Claude Code CLI installed: `npm install -g @anthropic-ai/claude-code`

---

## Basic Usage (Python)

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    async for event in query(
        prompt="Your task here",
        options=ClaudeAgentOptions(
            allowed_tools=["Read", "Edit", "Bash", "Glob", "Grep"],
        ),
    ):
        if hasattr(event, "result"):
            print(event.result)

asyncio.run(main())
```

---

## Built-in Tools

| Tool | Purpose |
|------|---------|
| `Read` | Read file contents |
| `Write` | Create/overwrite files |
| `Edit` | Apply targeted edits to files |
| `Bash` | Run shell commands |
| `Glob` | Find files by pattern |
| `Grep` | Search file contents |
| `WebSearch` | Search the web |
| `WebFetch` | Fetch a URL |

---

## Options

```python
ClaudeAgentOptions(
    # Tools
    allowed_tools=["Read", "Edit", "Bash"],

    # System prompt
    system_prompt="Your standing instructions",

    # MCP servers
    mcp_servers=[{
        "name": "my-server",
        "command": "python3",
        "args": ["server.py"],
    }],

    # Subagents
    # Include "subagent:name" in allowed_tools

    # Hooks
    pre_tool_use_hook=my_pre_hook,
    post_tool_use_hook=my_post_hook,

    # Project settings (loads CLAUDE.md)
    setting_sources=["project"],

    # Limits
    max_turns=50,
)
```

---

## Events

`query()` yields events as the agent works:

```python
async for event in query(prompt, options):
    # Check event type
    if hasattr(event, "result"):     # Final result
        print(event.result)
    elif hasattr(event, "content"):  # Streaming content
        print(event.content)
```

---

## MCP Server (Python)

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("server-name")

@mcp.tool()
def my_tool(arg: str) -> str:
    """Tool description for the agent."""
    return f"Result: {arg}"

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

---

## CLAUDE.md

Place in project root. Loaded when `setting_sources=["project"]`.

```markdown
# CLAUDE.md

## Build
- Run tests: `pytest`
- Lint: `ruff check .`

## Rules
- Always run tests after code changes
- Use type hints on all functions
- Never modify files in data/
```

---

## Auth

The SDK authenticates through Claude Code. Two options:

```bash
# Option 1: Claude subscription (Pro, Max, Teams, Enterprise)
# Run `claude` and log in via the browser — the SDK uses this automatically.
# No API key needed.

# Option 2: API key
export ANTHROPIC_API_KEY=your-key

# Cloud providers
export CLAUDE_CODE_USE_BEDROCK=1   # Amazon Bedrock
export CLAUDE_CODE_USE_VERTEX=1    # Google Vertex AI
export CLAUDE_CODE_USE_FOUNDRY=1   # Azure AI Foundry
```

Verify auth: `claude doctor`

---

## Docs

- [SDK overview](https://platform.claude.com/docs/en/agent-sdk/overview)
- [Quickstart](https://platform.claude.com/docs/en/agent-sdk/quickstart)
- [Agent loop](https://platform.claude.com/docs/en/agent-sdk/agent-loop)
- [Example agents](https://github.com/anthropics/claude-agent-sdk-demos)
- [Anthropic's guide to building agents](https://www.anthropic.com/engineering/building-agents-with-the-claude-agent-sdk)
