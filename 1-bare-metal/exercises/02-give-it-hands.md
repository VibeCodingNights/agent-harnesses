# Exercise 02: Give It Hands

One tool is a demo. Multiple tools make an agent useful.

---

## What You're Building

Expand your harness so the agent can:
- **Run shell commands** (not just Python)
- **Read files**
- **Write files**
- **Make HTTP requests**

Then refactor the tool execution into a clean dispatcher pattern that scales to any number of tools.

---

## Step 1: Define the Tools

```python
tools = [
    {
        "name": "bash",
        "description": "Run a shell command. Returns stdout and stderr.",
        "input_schema": {
            "type": "object",
            "properties": {
                "command": {"type": "string", "description": "The shell command to run"}
            },
            "required": ["command"]
        }
    },
    {
        "name": "read_file",
        "description": "Read the contents of a file.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Path to the file"}
            },
            "required": ["path"]
        }
    },
    {
        "name": "write_file",
        "description": "Write content to a file. Creates the file if it doesn't exist.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Path to the file"},
                "content": {"type": "string", "description": "Content to write"}
            },
            "required": ["path", "content"]
        }
    },
    {
        "name": "http_get",
        "description": "Make an HTTP GET request and return the response body.",
        "input_schema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL to fetch"}
            },
            "required": ["url"]
        }
    },
]
```

---

## Step 2: The Dispatcher

Instead of a single `execute_python` function, build a dispatcher. A dictionary that maps tool names to functions:

```python
import subprocess
import requests

def run_bash(command: str) -> str:
    result = subprocess.run(
        command, shell=True,
        capture_output=True, text=True, timeout=30,
    )
    output = result.stdout
    if result.stderr:
        output += f"\nSTDERR:\n{result.stderr}"
    return output if output else "(no output)"

def read_file(path: str) -> str:
    try:
        with open(path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: {path} not found"

def write_file(path: str, content: str) -> str:
    with open(path, 'w') as f:
        f.write(content)
    return f"Wrote {len(content)} chars to {path}"

def http_get(url: str) -> str:
    try:
        resp = requests.get(url, timeout=10)
        return resp.text[:5000]  # truncate for context window
    except Exception as e:
        return f"Error: {e}"


# The dispatcher: tool name → function
TOOL_DISPATCH = {
    "bash": lambda args: run_bash(args["command"]),
    "read_file": lambda args: read_file(args["path"]),
    "write_file": lambda args: write_file(args["path"], args["content"]),
    "http_get": lambda args: http_get(args["url"]),
}
```

---

## Step 3: Update the Loop

Replace the hardcoded `execute_python` call with the dispatcher:

```python
def run_agent(task: str):
    messages = [{"role": "user", "content": task}]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            tools=tools,
            messages=messages,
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
                    # Dispatch to the right function
                    handler = TOOL_DISPATCH.get(block.name)
                    if handler:
                        print(f"  [{block.name}: {str(block.input)[:100]}]")
                        result = handler(block.input)
                        print(f"  [→ {result[:200]}]")
                    else:
                        result = f"Unknown tool: {block.name}"

                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })
            messages.append({"role": "user", "content": tool_results})
```

---

## What Just Happened

Your agent now has hands. It can touch the filesystem, run arbitrary commands, and reach the internet. The dispatcher pattern means adding a new tool is one dictionary entry and one function. The loop doesn't change.

Notice the shape: every tool takes arguments, does something in the world, and returns a string. That's the interface. The model generates structured intent. The harness translates intent into action. The result flows back as observation.

This is exactly how MCP works, by the way. MCP is just a protocol for defining and connecting these tool functions across process boundaries. You'll see that in Track 2.

---

## Try This

```python
run_agent("Create a project directory called 'my-app' with an index.html and a style.css. Put real content in both files. Then list the directory to confirm.")
```

Watch the agent plan, execute, and verify — multiple tool calls in sequence.

```python
run_agent("What's the weather like? Find a public weather API and get the current conditions for San Francisco.")
```

Watch it figure out which API to hit, make the request, and interpret the result.

---

## The Security Question

Your agent can run `rm -rf /`. It can `curl` your credentials somewhere. Right now there's nothing stopping it.

Production harnesses solve this with sandboxing (E2B, Docker), permission systems, and allowlists. Your bare-metal harness doesn't have these. That's fine for tonight. But notice the gap — it's the same gap that the security night was about.

---

## What You Have

```
✅  The agent loop
✅  Multiple tools (bash, files, HTTP)
✅  Clean dispatcher pattern
❌  Memory (state between sessions)
❌  Verification (checking its own work)
```

→ [Next: Give It Memory](03-give-it-memory.md)
