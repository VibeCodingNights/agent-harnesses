# Anatomy of the SDK

Everything in the Claude Agent SDK maps to something you already understand.

---

## The Mapping

| You Built | SDK Equivalent | What It Does Better |
|-----------|---------------|-------------------|
| `while True` loop + API calls | `query()` | Streams events, handles errors, manages turns automatically |
| `TOOL_DISPATCH` dictionary | `allowed_tools` | Built-in tools (Read, Edit, Bash, Glob, Grep) — no implementation needed |
| `messages` list growing forever | Context compaction | Automatically summarizes old context when the window fills |
| `state.json` + `RULES.md` | Sessions + `CLAUDE.md` | Session persistence, project-level instructions loaded automatically |
| System prompt with rules | `system_prompt` option | Same thing, cleaner injection |
| Nothing (you didn't build this) | Subagents | Isolated context windows for delegated tasks |
| Nothing (you didn't build this) | MCP | Protocol for pluggable tools across process boundaries |
| Nothing (you didn't build this) | Hooks | Pre/post processing on every tool call |

---

## `query()` Is Your While Loop

Your loop:
```python
while True:
    response = client.messages.create(...)
    if response.stop_reason == "end_turn":
        break
    # handle tool calls...
```

The SDK:
```python
async for event in query(
    prompt="Find and fix the bug in auth.py",
    options=ClaudeAgentOptions(allowed_tools=["Read", "Edit", "Bash"]),
):
    print(event)
```

Same loop. But `query()` also handles: streaming events so you see progress in real time, automatic retry on transient errors, context compaction when the window fills, and clean shutdown on interrupts.

---

## Built-in Tools Are Your Dispatcher

Your dispatcher was a dictionary mapping names to functions. You wrote `run_bash`, `read_file`, `write_file` by hand.

The SDK ships with tools that already work:

| Tool | What It Does |
|------|-------------|
| `Read` | Read file contents |
| `Edit` | Apply edits to files |
| `Write` | Create/overwrite files |
| `Bash` | Execute shell commands |
| `Glob` | Find files by pattern |
| `Grep` | Search file contents |
| `WebSearch` | Search the web |
| `WebFetch` | Fetch a URL |

You don't implement these. You just include them in `allowed_tools`. The SDK handles execution, output capture, and result injection.

---

## Context Compaction Is What You Were Missing

Remember how your `messages` list grew without bound? After enough tool calls, you'd hit the context window limit and crash.

The SDK solves this with compaction: when context reaches a threshold, it summarizes older turns into a condensed representation and drops the originals. The agent "remembers" the gist without carrying every raw tool output.

You can also configure this:
```python
options = ClaudeAgentOptions(
    max_turns=50,              # limit total turns
)
```

---

## CLAUDE.md Is Your RULES.md

Your harness loaded `.harness/RULES.md` into the system prompt on boot. The SDK does the same thing with `CLAUDE.md`:

```markdown
# CLAUDE.md (in your project root)

## Project Structure
- Python 3.12, using Poetry for dependency management
- Tests in tests/ directory, run with pytest
- All functions must have type hints

## Rules
- Never modify files in the data/ directory
- Run pytest after every code change
- Use snake_case for all function names
```

When you set `setting_sources=["project"]`, the SDK walks up from the working directory looking for `CLAUDE.md` and loads it into context. Same pattern you built. Same purpose. More conventional.

---

## Subagents Are New

This you didn't build. And it solves a real problem.

Your bare-metal harness had one context window. One agent doing everything. As tasks got complex, the context filled with irrelevant intermediate work — research output polluting the coding context, debugging noise crowding out the plan.

Subagents are isolated agent sessions that a parent can spawn:

```python
options = ClaudeAgentOptions(
    allowed_tools=["Read", "Edit", "Bash",
                    "subagent:researcher", "subagent:tester"],
)
```

The parent says "research the best sorting algorithm for this use case." The SDK spawns a new agent session with fresh context. The researcher does its work, returns a result. The parent gets a clean summary — not the raw tool calls, not the dead ends.

This is a **context firewall**. It keeps the parent's context focused. Sub-tasks run in isolation. Only results flow back up.

---

## MCP Is Your Dispatcher, Standardized

Your `TOOL_DISPATCH` dictionary worked inside one Python process. MCP (Model Context Protocol) is the same idea, but as a protocol — tools defined in one process, consumed by another.

This means:
- Tools can be written in any language
- Tools can run on a remote server
- Tools are shareable and composable (Docker's MCP catalog has 200+)
- Adding a tool to your agent is a configuration change, not a code change

You'll build an MCP server in [exercise 02](exercises/02-mcp-in-30-min.md).

---

## Hooks Are Your Verification, Generalized

Your bare-metal harness had a `verify` tool the agent could choose to use. Hooks are more powerful — they're functions that run automatically before or after every tool call:

```python
options = ClaudeAgentOptions(
    pre_tool_use_hook=my_validation_function,
    post_tool_use_hook=my_logging_function,
)
```

Use cases:
- **Log every tool call** for debugging and audit
- **Block dangerous commands** before they execute
- **Transform tool output** before the agent sees it
- **Inject verification** after file writes

Hooks are the harness's immune system. They enforce constraints mechanically, not verbally.

---

## The Upgrade Path

Your bare-metal harness → the SDK isn't a rewrite. It's a replacement of the infrastructure while keeping the concepts:

```
Your loop          →  query()
Your tools         →  allowed_tools + MCP
Your state file    →  sessions
Your rules file    →  CLAUDE.md
Your verify tool   →  hooks
Nothing            →  subagents, compaction
```

The mental model stays the same. The implementation gets serious.

→ Start with [exercise 01](exercises/01-first-agent.md)
