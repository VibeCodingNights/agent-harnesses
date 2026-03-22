# Exercise 04: Hooks and Rules

In Track 1, you built a `verify` tool the agent could *choose* to use. Hooks are stronger. They run automatically on every tool call, whether the agent remembers to check or not.

---

## What Hooks Are

A hook is a function that runs before or after a tool call:

- **Pre-tool hooks**: Inspect and optionally block a tool call before it executes
- **Post-tool hooks**: Inspect the result after execution, log it, transform it

This is the harness's immune system. The agent can't bypass it.

---

## Step 1: A Logging Hook

Start simple. Log every tool call so you can see exactly what the agent does:

```python
import asyncio
from datetime import datetime
from claude_agent_sdk import query, ClaudeAgentOptions

LOG_FILE = "agent_activity.log"

def log_tool_call(tool_name, tool_input, **kwargs):
    """Log every tool call to a file."""
    with open(LOG_FILE, "a") as f:
        f.write(f"[{datetime.now().isoformat()}] {tool_name}: {str(tool_input)[:200]}\n")

async def main():
    async for event in query(
        prompt="Create a Python project with a README, main.py, and tests.",
        options=ClaudeAgentOptions(
            allowed_tools=["Bash", "Read", "Write", "Edit"],
            pre_tool_use_hook=log_tool_call,
        ),
    ):
        if hasattr(event, "result"):
            print(event.result)

asyncio.run(main())
```

After the run, read `agent_activity.log`. You'll see every action the agent took, timestamped. This is the foundation for audit, debugging, and the failure→rule pipeline.

---

## Step 2: A Safety Hook

Block dangerous operations before they execute:

```python
BLOCKED_PATTERNS = [
    "rm -rf",
    "DROP TABLE",
    "curl.*|.*sh",       # piping curl to shell
    "> /dev/sda",
    "chmod 777",
]

def safety_hook(tool_name, tool_input, **kwargs):
    """Block dangerous commands."""
    if tool_name == "Bash":
        command = tool_input.get("command", "")
        for pattern in BLOCKED_PATTERNS:
            import re
            if re.search(pattern, command):
                # Return a rejection — the tool call won't execute
                return {
                    "blocked": True,
                    "reason": f"Blocked: matches safety pattern '{pattern}'"
                }
    return None  # Allow the call
```

The agent asks to run a shell command. The hook inspects it before execution. If it matches a blocked pattern, the tool call is rejected and the agent gets a message explaining why. The dangerous command never runs.

---

## Step 3: The Rules File, Mechanical

In Track 1, your RULES.md relied on the agent reading and following rules voluntarily. Hooks can enforce rules mechanically:

```python
def enforce_testing_rule(tool_name, tool_input, **kwargs):
    """After any file write to a .py file, remind to test."""
    if tool_name in ("Write", "Edit"):
        path = tool_input.get("path", "") or tool_input.get("file_path", "")
        if path.endswith(".py") and not path.startswith("test_"):
            # This doesn't block — it adds a note to the tool result
            return {
                "post_message": "Remember: run pytest after modifying Python files (per project rules)"
            }
    return None
```

Rules stop being suggestions and become enforcement. The harness ensures constraints hold regardless of what the agent "decides" to do.

---

## Step 4: Compose Hooks

Real harnesses compose multiple hooks. A logging hook + a safety hook + a rules hook:

```python
def combined_hook(tool_name, tool_input, **kwargs):
    # Always log
    log_tool_call(tool_name, tool_input)

    # Check safety
    safety_result = safety_hook(tool_name, tool_input)
    if safety_result and safety_result.get("blocked"):
        return safety_result

    # Enforce rules
    return enforce_testing_rule(tool_name, tool_input)

async def main():
    async for event in query(
        prompt="Set up a new Python project with CI configuration.",
        options=ClaudeAgentOptions(
            allowed_tools=["Bash", "Read", "Write", "Edit", "Glob"],
            pre_tool_use_hook=combined_hook,
            setting_sources=["project"],  # Load CLAUDE.md
        ),
    ):
        if hasattr(event, "result"):
            print(event.result)
```

---

## The Harness Engineering Loop

This is where Hashimoto's insight lands concretely:

1. Agent runs and makes a mistake
2. You see it in the activity log (hook #1)
3. You write a hook that prevents that class of mistake (hook #2 or #3)
4. Optionally, update CLAUDE.md so the agent understands *why* the constraint exists
5. The mistake is permanently prevented

The harness accumulates intelligence. The model doesn't learn. But the infrastructure around it does — through hooks, rules, and CLAUDE.md files that grow over time.

This is what OpenAI meant when they said "human taste is captured once, then enforced continuously on every line of code." Hooks are the mechanism.

---

## What You've Built Across Track 2

```
✅  SDK-powered agent loop (query())
✅  Built-in tools + MCP (pluggable tools)
✅  Subagents (context firewalls)
✅  Hooks (mechanical enforcement)
✅  CLAUDE.md (institutional knowledge)
✅  The complete harness pattern, production-grade
```

You understand what a harness is from building one bare-metal. You understand the production version from mapping it back. Now the question: what do you harness it to?

→ [Next: Track 3 — The Frontier](../../3-the-frontier/)
