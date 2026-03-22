# Exercise 03: Give It Memory

Your agent is amnesiac. Every run starts from zero. It has no idea what happened last time.

---

## The Problem

Run your agent. Ask it to create a project. It does. Great.

Close the script. Run it again. Ask it to continue working on the project.

It has no idea what project you're talking about.

The context window is volatile. It exists for one session. The model has no built-in persistence. If you want memory, the harness has to provide it.

---

## Three Layers of Memory

Memory isn't one thing. It's at least three:

**1. Session state** — what the agent is currently working on, what steps are complete, what's next. This is like a to-do list on a desk.

**2. Institutional knowledge** — rules, conventions, past mistakes, project structure. This is like an employee handbook that gets updated when things go wrong.

**3. Semantic recall** — the ability to find relevant past information when it's needed. This is like being able to search your notes.

Tonight you'll build the first two. The third (vector databases) is in Track 3.

---

## Step 1: Session State

The simplest memory. A JSON file that tracks what the agent is doing.

```python
import json
from pathlib import Path

STATE_FILE = Path(".harness/state.json")

def load_state() -> dict:
    """Load session state from disk."""
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {"task": None, "steps_completed": [], "notes": []}

def save_state(state: dict):
    """Persist session state to disk."""
    STATE_FILE.parent.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2))
```

Now modify your agent to load state at the start and save it at the end:

```python
def run_agent(task: str):
    state = load_state()

    # Build the initial context with memory
    system_prompt = "You are an agent with access to tools."

    if state["task"]:
        system_prompt += f"""

You are resuming a previous session.
Previous task: {state['task']}
Steps completed: {json.dumps(state['steps_completed'])}
Notes from last session: {json.dumps(state['notes'])}

Continue where you left off. Don't repeat completed work."""

    messages = [{"role": "user", "content": task}]

    # ... your existing agent loop ...

    # After the loop completes, save state
    state["task"] = task
    save_state(state)
```

---

## Step 2: Let the Agent Write Its Own Memory

Don't just save state from the outside. Give the agent a tool to take notes:

```python
# Add to your tools list
{
    "name": "save_note",
    "description": "Save a note to persistent memory. Use this to record important findings, decisions, or context you'll need later.",
    "input_schema": {
        "type": "object",
        "properties": {
            "note": {"type": "string", "description": "The note to save"}
        },
        "required": ["note"]
    }
}
```

```python
# Add to your dispatcher
def save_note(note: str) -> str:
    state = load_state()
    state["notes"].append({
        "timestamp": datetime.now().isoformat(),
        "content": note
    })
    save_state(state)
    return f"Note saved. Total notes: {len(state['notes'])}"

TOOL_DISPATCH["save_note"] = lambda args: save_note(args["note"])
```

Now the agent can decide what's worth remembering. It writes to its own memory. Next session, it reads its own notes back.

---

## Step 3: Institutional Knowledge — The Rules File

This is the Hashimoto pattern. A markdown file that accumulates wisdom:

```python
RULES_FILE = Path(".harness/RULES.md")

def load_rules() -> str:
    """Load the rules file."""
    if RULES_FILE.exists():
        return RULES_FILE.read_text()
    return ""

def add_rule(rule: str):
    """Add a new rule to the rules file."""
    RULES_FILE.parent.mkdir(exist_ok=True)
    with open(RULES_FILE, "a") as f:
        f.write(f"\n- {rule}")
```

Inject the rules into the system prompt:

```python
rules = load_rules()
if rules:
    system_prompt += f"""

## Rules (from past experience)
{rules}

Follow these rules. They exist because of past mistakes."""
```

And give the agent a tool to add rules:

```python
{
    "name": "add_rule",
    "description": "Add a permanent rule. Use this when you discover a mistake or a better way to do something. The rule will persist across all future sessions.",
    "input_schema": {
        "type": "object",
        "properties": {
            "rule": {"type": "string", "description": "The rule to add"}
        },
        "required": ["rule"]
    }
}
```

---

## What Just Happened

Your agent now survives between sessions. It:
- Loads previous task state on boot
- Reads accumulated rules from past runs
- Can take notes during a session
- Can add permanent rules that apply to all future sessions

Run it a few times. Watch the `.harness/` directory grow. That directory *is* the harness's memory — human-readable, version-controllable, debuggable.

This is exactly the pattern Manus and OpenAI's Codex team converged on independently: filesystem-as-memory. Not a database. Not a vector store. Files. Because files are inspectable, editable, and compose with every other tool that exists.

---

## The Shift Handoff

Notice what you've built: a system where one agent session can hand off to the next. The state file is the handoff document. The rules file is institutional knowledge. This is exactly how Anthropic's engineering team describes it — "analogous to a shift handoff between engineers who've never met."

---

## What You Have

```
✅  The agent loop
✅  Multiple tools
✅  Session state (JSON)
✅  Institutional knowledge (RULES.md)
✅  Agent-written memory (notes)
❌  Verification (checking its own work)
```

→ [Next: Teach It to Check](04-teach-it-to-check.md)
