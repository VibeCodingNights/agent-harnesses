# Exercise 01: First Agent

Your bare-metal harness was ~100 lines. The SDK version is ~10.

---

## Hello Agent

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    async for event in query(
        prompt="What files are in this directory? List them with their sizes.",
        options=ClaudeAgentOptions(
            allowed_tools=["Bash", "Glob", "Read"],
        ),
    ):
        # Events stream as the agent works
        if hasattr(event, "result"):
            print(event.result)

asyncio.run(main())
```

Run it. The agent lists your files. It used `Glob` to find them and `Bash` to get sizes. You didn't implement those tools. The SDK did.

---

## What's Happening Under the Hood

The SDK is running your bare-metal pattern:
1. **Loop**: `query()` runs the agent loop internally — calling the API, dispatching tools, feeding results back
2. **Tool dispatch**: `allowed_tools` tells the SDK which built-in tools to expose. It handles execution
3. **Context**: The SDK manages the message history, including compaction if it gets long
4. **Events**: Instead of your `print` statements, the SDK streams typed events you can inspect

---

## Explore the Events

```python
async def main():
    async for event in query(
        prompt="Create a file called hello.py that prints 'hello world', then run it.",
        options=ClaudeAgentOptions(
            allowed_tools=["Bash", "Write", "Read"],
        ),
    ):
        # Print everything to see the event stream
        print(f"[{type(event).__name__}] {event}")

asyncio.run(main())
```

You'll see events for: the agent thinking, tool calls being made, tool results coming back, and the final response. This is the same loop you built — you're just observing it from the outside now.

---

## Add a System Prompt

```python
options = ClaudeAgentOptions(
    allowed_tools=["Bash", "Read", "Write", "Edit"],
    system_prompt="""You are a careful engineer.
After writing any code, always run it to verify it works.
If tests fail, fix the code and try again.""",
)
```

This is your system prompt injection from Track 1. Same concept — giving the agent standing instructions.

---

## Use CLAUDE.md

Create a `CLAUDE.md` in your project directory:

```markdown
# Project Rules

- Python 3.12 with type hints on all functions
- Run pytest after every code change
- Never overwrite files without reading them first
- Use pathlib, not os.path
```

Then enable project settings:

```python
options = ClaudeAgentOptions(
    allowed_tools=["Bash", "Read", "Write", "Edit"],
    setting_sources=["project"],  # loads CLAUDE.md
)
```

The SDK walks up from the working directory, finds `CLAUDE.md`, and injects it into context. This is your `RULES.md` from Track 1 — same pattern, standard location.

---

## Try This

```python
# A bug-fixing agent
async for event in query(
    prompt="Find and fix any bugs in the Python files in this directory. Run tests to verify.",
    options=ClaudeAgentOptions(
        allowed_tools=["Bash", "Read", "Edit", "Glob", "Grep"],
        setting_sources=["project"],
    ),
):
    if hasattr(event, "result"):
        print(event.result)
```

This is a real agent. It searches your codebase, reads files, identifies issues, edits them, runs tests, and iterates until they pass. Ten lines of code. The harness does the rest.

---

## What You Have

```
✅  SDK-powered agent loop
✅  Built-in tools (no implementation needed)
✅  System prompt + CLAUDE.md
✅  Event streaming
```

→ [Next: MCP in 30 Minutes](02-mcp-in-30-min.md)
