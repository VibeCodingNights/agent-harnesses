# Exercise: Bring Your Own

You came with something. A domain, a workflow, a problem your agent can't reach.

This is scaffolding to help you build the harness for it.

---

## The Checklist

Every harness answers five questions. Walk through them for your domain:

### 1. What's the loop?

What does reason → act → observe → repeat look like in your domain?

- Coding: write code → run it → read errors → fix
- Research: hypothesize → search → read → update model
- Ops: monitor → detect → diagnose → act → verify

**Your domain**: ______ → ______ → ______ → ______

### 2. What are the tools?

What does the agent need to *do*? List the actions, not the technologies.

- Read files? Write files? Run commands?
- Call APIs? Which ones?
- Query databases? Which ones?
- Interact with services? (Slack, email, calendar, CMS, etc.)

For each action, decide: **built-in tool, MCP server, or custom tool?**

| Action | Implementation |
|--------|---------------|
| | |
| | |
| | |

### 3. What's the context?

What does the agent need to *know* at each step?

- What standing instructions does it need? (→ system prompt / CLAUDE.md)
- What changes between runs? (→ session state)
- What accumulated knowledge should carry forward? (→ rules/knowledge files)

### 4. What's the memory?

What needs to survive between sessions?

- Task progress (what's done, what's next)
- Accumulated rules / lessons learned
- Reference data the agent built or curated

Where does it live? (Files are the simplest answer. Start there.)

### 5. What's the verification?

How does the agent know if it worked?

- Binary signal (test passes, API returns 200)
- Metric (latency dropped, error rate fell)
- Human review (the output looks right to you)
- Self-critique (the agent reviews its own output)

The tighter and faster this feedback loop is, the better your harness will work. If verification requires human review, design the harness so the human review step is structured and efficient.

---

## The Template

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

SYSTEM_PROMPT = """
You are a [domain] agent.

## Your Process
1. [First step in your loop]
2. [Second step]
3. [Verification step]
4. [Memory/state update step]

## Rules
- [Constraint from your domain]
- [Another constraint]
- [Verification requirement]
"""

async def main():
    async for event in query(
        prompt="[Your task]",
        options=ClaudeAgentOptions(
            system_prompt=SYSTEM_PROMPT,
            allowed_tools=[
                "Read", "Write", "Edit", "Bash",
                # Add your MCP servers:
                # "WebSearch", "WebFetch",
            ],
            mcp_servers=[
                # Your custom MCP servers:
                # {"name": "my-domain", "command": "python3", "args": ["my_server.py"]},
            ],
            setting_sources=["project"],
        ),
    ):
        if hasattr(event, "result"):
            print(event.result)

asyncio.run(main())
```

---

## Domains People Have Brought

These aren't prescriptions. They're starting points from past nights:

**Data pipeline agent**: Monitors data quality, detects schema drift, fixes transformations. MCP server wrapping database queries and dbt commands.

**Content agent**: Drafts, edits, publishes. MCP server wrapping CMS API. Verification: automated style guide checks + human review queue.

**Finance agent**: Reads portfolio data, runs calculations, generates reports. MCP server wrapping brokerage API. Verification: sanity checks on calculated values.

**Personal assistant**: Manages calendar, drafts emails, tracks tasks. MCP servers for Google Calendar, Gmail. Verification: human confirmation before sending.

**Blender agent**: Generates 3D scenes from descriptions. MCP server wrapping Blender's Python API. Verification: render a preview, screenshot, critique.

**Hardware/robotics**: Plans actions, sends commands, reads sensor data. MCP server wrapping serial/network interfaces. Verification: sensor readings match expected state.

---

## The Hard Question

What's the verification signal in your domain?

If it's fast and binary (tests, health checks, API responses), your harness will work well. If it's slow and ambiguous (human judgment, delayed outcomes), you're on the frontier. Both are worth building tonight — the first gets results, the second pushes the field forward.
