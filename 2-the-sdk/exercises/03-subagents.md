# Exercise 03: Subagents

Your bare-metal harness had one context window. One agent doing everything. As tasks got complex, the context filled with noise from every subtask — research clutter, debugging output, irrelevant file contents.

Subagents solve this. They're isolated agent sessions that a parent can spawn for specific work.

---

## The Problem

Ask your agent to "research the best Python testing framework, then write a test suite for auth.py."

With one agent, the research phase fills the context with comparisons of pytest vs unittest vs nose. By the time it gets to writing tests, the context is 80% research output the agent no longer needs but can't forget.

With subagents, the parent spawns a researcher. The researcher does its work in a fresh context. Returns a summary. The parent gets the answer without the noise.

---

## How It Works

The SDK lets you define subagents that the parent can invoke as tools:

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    async for event in query(
        prompt="""
        I need to build a CLI tool in Python.
        1. First, research the best CLI framework (consider click, typer, argparse, fire)
        2. Then create a CLI app with commands for 'greet', 'count-words', and 'reverse'
        3. Write tests for all commands
        """,
        options=ClaudeAgentOptions(
            allowed_tools=[
                "Read", "Write", "Edit", "Bash", "Glob", "Grep",
                "subagent:researcher",
                "subagent:tester",
            ],
            # Subagents get their own context windows
        ),
    ):
        if hasattr(event, "result"):
            print(event.result)

asyncio.run(main())
```

The parent agent sees `subagent:researcher` and `subagent:tester` as tools it can invoke. When it calls the researcher, a new agent session starts with fresh context. The researcher does its work — reading docs, comparing options — and returns a result. The parent gets a clean summary.

---

## Why This Matters

Subagents are a **context firewall**. They prevent one phase of work from polluting the context of another phase.

Think of it like delegation in a team:
- The manager doesn't sit in on every research meeting. They get a summary.
- The researcher doesn't need to know about the codebase. They just answer a question.
- The tester doesn't need the research output. They just need the code.

Each agent operates in a clean context with only the information relevant to its task.

---

## The Parallel Play

Subagents can run in parallel. If you have three independent tasks, the parent can spawn three subagents simultaneously. Each runs in its own context window:

```python
# The parent might plan:
# 1. subagent:researcher → "what's the best CLI framework?"
# 2. Meanwhile, subagent:researcher → "what's the standard project structure for Python CLIs?"
# 3. Wait for both, then proceed with building
```

This is how Claude Code's agent delegation works internally. And it's the pattern that the Manus team and OpenAI's Codex team converged on for complex tasks.

---

## Build It

Try a multi-phase task:

```python
async for event in query(
    prompt="""
    Audit this project directory:
    1. Research: read all Python files and identify code quality issues
    2. Fix: address the top 3 most impactful issues
    3. Test: write and run tests to verify the fixes
    4. Report: create a summary document of what changed and why
    """,
    options=ClaudeAgentOptions(
        allowed_tools=[
            "Read", "Write", "Edit", "Bash", "Glob", "Grep",
            "subagent:researcher", "subagent:tester",
        ],
        setting_sources=["project"],
    ),
):
    if hasattr(event, "result"):
        print(event.result)
```

Watch the parent delegate research to a subagent, receive a clean summary, then proceed to fix issues with a focused context.

---

## When to Use Subagents

Use them when:
- A task has distinct phases (research → implement → test)
- Intermediate work would pollute the parent's context
- Subtasks are independent and can run in parallel
- You want to give different phases different tool access (researcher gets web search, implementer gets file edit)

Skip them when:
- The task is simple and linear
- All context is needed at every step
- The overhead of spawning a new session isn't worth the context isolation

---

→ [Next: Hooks and Rules](04-hooks-and-rules.md)
