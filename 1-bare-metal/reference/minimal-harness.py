"""
Minimal Agent Harness — Reference Implementation

~100 lines of logic. Implements the five components:
1. The Loop       — while True + API call
2. Tool Dispatch  — dictionary of handler functions
3. Context Mgmt   — system prompt injection (minimal)
4. Memory         — state.json + RULES.md
5. Verification   — verify tool + failure protocol

This is not production code. It's a teaching artifact.
It shows the pattern that every production harness implements.
"""

import anthropic
import subprocess
import requests
import json
from datetime import datetime
from pathlib import Path

# --- Config ---
MODEL = "claude-sonnet-4-20250514"
STATE_FILE = Path(".harness/state.json")
RULES_FILE = Path(".harness/RULES.md")
client = anthropic.Anthropic()

# --- Memory ---
def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {"task": None, "steps_completed": [], "notes": []}

def save_state(state: dict):
    STATE_FILE.parent.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2))

def load_rules() -> str:
    return RULES_FILE.read_text() if RULES_FILE.exists() else ""

# --- Tool Handlers ---
def run_bash(command: str) -> str:
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
    out = result.stdout + (f"\nSTDERR:\n{result.stderr}" if result.stderr else "")
    return out or "(no output)"

def read_file(path: str) -> str:
    try:
        return Path(path).read_text()
    except FileNotFoundError:
        return f"Error: {path} not found"

def write_file(path: str, content: str) -> str:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(content)
    return f"Wrote {len(content)} chars to {path}"

def http_get(url: str) -> str:
    try:
        return requests.get(url, timeout=10).text[:5000]
    except Exception as e:
        return f"Error: {e}"

def save_note(note: str) -> str:
    state = load_state()
    state["notes"].append({"time": datetime.now().isoformat(), "content": note})
    save_state(state)
    return f"Note saved ({len(state['notes'])} total)"

def add_rule(rule: str) -> str:
    RULES_FILE.parent.mkdir(exist_ok=True)
    with open(RULES_FILE, "a") as f:
        f.write(f"\n- {rule}")
    return f"Rule added: {rule}"

def verify(description: str, command: str) -> str:
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
    status = "PASSED" if result.returncode == 0 else "FAILED"
    out = f"Verification [{status}]: {description}\n"
    if result.stdout: out += result.stdout[:500] + "\n"
    if result.stderr: out += result.stderr[:500] + "\n"
    return out

# --- Dispatch Table ---
TOOL_DISPATCH = {
    "bash":       lambda a: run_bash(a["command"]),
    "read_file":  lambda a: read_file(a["path"]),
    "write_file": lambda a: write_file(a["path"], a["content"]),
    "http_get":   lambda a: http_get(a["url"]),
    "save_note":  lambda a: save_note(a["note"]),
    "add_rule":   lambda a: add_rule(a["rule"]),
    "verify":     lambda a: verify(a["description"], a["command"]),
}

# --- Tool Definitions (for the API) ---
TOOLS = [
    {"name": "bash", "description": "Run a shell command.", "input_schema": {"type": "object", "properties": {"command": {"type": "string"}}, "required": ["command"]}},
    {"name": "read_file", "description": "Read a file.", "input_schema": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}},
    {"name": "write_file", "description": "Write to a file.", "input_schema": {"type": "object", "properties": {"path": {"type": "string"}, "content": {"type": "string"}}, "required": ["path", "content"]}},
    {"name": "http_get", "description": "HTTP GET request.", "input_schema": {"type": "object", "properties": {"url": {"type": "string"}}, "required": ["url"]}},
    {"name": "save_note", "description": "Save a note to persistent memory.", "input_schema": {"type": "object", "properties": {"note": {"type": "string"}}, "required": ["note"]}},
    {"name": "add_rule", "description": "Add a permanent rule for all future sessions.", "input_schema": {"type": "object", "properties": {"rule": {"type": "string"}}, "required": ["rule"]}},
    {"name": "verify", "description": "Run a verification check (command should exit 0 on success).", "input_schema": {"type": "object", "properties": {"description": {"type": "string"}, "command": {"type": "string"}}, "required": ["description", "command"]}},
]

# --- The Agent Loop ---
def run_agent(task: str):
    state = load_state()
    rules = load_rules()

    system = "You are an agent with access to tools. Work step by step. Verify your work before reporting completion."
    if state["task"]:
        system += f"\n\nResuming. Previous task: {state['task']}\nCompleted: {json.dumps(state['steps_completed'])}\nNotes: {json.dumps(state['notes'])}"
    if rules:
        system += f"\n\n## Rules (from past experience)\n{rules}\n\nFollow these rules. They exist because of past mistakes."

    messages = [{"role": "user", "content": task}]

    while True:
        response = client.messages.create(
            model=MODEL, max_tokens=4096,
            system=system, tools=TOOLS, messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    print(block.text)
            break

        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    handler = TOOL_DISPATCH.get(block.name)
                    result = handler(block.input) if handler else f"Unknown tool: {block.name}"
                    print(f"  [{block.name}] → {result[:150]}")
                    tool_results.append({"type": "tool_result", "tool_use_id": block.id, "content": result})
            messages.append({"role": "user", "content": tool_results})

    state["task"] = task
    save_state(state)

# --- Entry Point ---
if __name__ == "__main__":
    import sys
    task = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else input("Task: ")
    run_agent(task)
