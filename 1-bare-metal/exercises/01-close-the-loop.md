# Exercise 01: Close the Loop

The simplest possible harness. An agent that can execute its own code.

---

## What You're Building

A Python script that:
1. Sends a prompt to Claude
2. Detects when Claude wants to run a tool (execute code)
3. Actually runs it
4. Feeds the result back
5. Lets Claude reason about the output and continue

This is the agent loop. Everything else builds on this.

---

## Step 1: The Single Call

Start with what you already know. A normal API call:

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=4096,
    messages=[{"role": "user", "content": "Write a Python function that checks if a number is prime."}],
)

print(response.content[0].text)
```

Run it. Claude writes a function. Prints it to your terminal. Dead end. The function exists as text. Nobody ran it. Nobody knows if it works.

---

## Step 2: Give It a Tool

Now define a tool the model can call. We'll start with one: execute Python code.

```python
tools = [
    {
        "name": "run_python",
        "description": "Execute Python code and return stdout/stderr.",
        "input_schema": {
            "type": "object",
            "properties": {
                "code": {
                    "type": "string",
                    "description": "Python code to execute"
                }
            },
            "required": ["code"]
        }
    }
]
```

Add it to your API call:

```python
response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=4096,
    tools=tools,
    messages=[{
        "role": "user",
        "content": "Write a function that checks if a number is prime, then test it on 17, 4, and 97."
    }],
)
```

Look at `response.stop_reason`. If it's `"tool_use"`, Claude wants to run code. It's asking you — the harness — to execute something.

---

## Step 3: Execute the Tool Call

```python
import subprocess
import json

def execute_python(code: str) -> str:
    """Run Python code in a subprocess. Return stdout + stderr."""
    result = subprocess.run(
        ["python3", "-c", code],
        capture_output=True,
        text=True,
        timeout=10,
    )
    output = result.stdout
    if result.stderr:
        output += f"\nSTDERR:\n{result.stderr}"
    return output if output else "(no output)"
```

This is the hand. The model said "run this." The harness runs it.

---

## Step 4: The Loop

Now close it. When Claude asks to run code, execute it, feed the result back, and let Claude continue:

```python
import anthropic
import subprocess

client = anthropic.Anthropic()

tools = [
    {
        "name": "run_python",
        "description": "Execute Python code and return stdout/stderr.",
        "input_schema": {
            "type": "object",
            "properties": {
                "code": {"type": "string", "description": "Python code to execute"}
            },
            "required": ["code"]
        }
    }
]

def execute_python(code: str) -> str:
    result = subprocess.run(
        ["python3", "-c", code],
        capture_output=True, text=True, timeout=10,
    )
    output = result.stdout
    if result.stderr:
        output += f"\nSTDERR:\n{result.stderr}"
    return output if output else "(no output)"

def run_agent(task: str):
    messages = [{"role": "user", "content": task}]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            tools=tools,
            messages=messages,
        )

        # Collect assistant response
        messages.append({"role": "assistant", "content": response.content})

        # If the model is done, print final text and exit
        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    print(block.text)
            break

        # If the model wants to use a tool, execute it
        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"  [executing: {block.name}]")
                    result = execute_python(block.input["code"])
                    print(f"  [result: {result[:200]}]")
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })
            messages.append({"role": "user", "content": tool_results})

run_agent("Write a function that checks if a number is prime. Test it on 17, 4, and 97.")
```

---

## What Just Happened

Run it. Watch.

Claude writes a function. Then — instead of stopping — it asks the harness to execute it. The harness runs the code in a subprocess. The output goes back to Claude. Claude reads the output, confirms the tests passed, and reports back.

The loop closed. The agent wrote code AND ran it AND observed the results AND reasoned about them.

That `while True` loop is the agent loop. That `execute_python` function is tool dispatch. The `messages` list is the context. You just built the core of every agent framework that exists.

---

## Try This

Change the prompt. Ask it to:
- "Write a script that fetches the current time from a public API and prints it"
- "Write a function with a bug in it, then debug it"
- "Create a file called hello.txt with some content, then read it back"

That last one will fail — your agent can only run Python, it can't read files yet. That's what [exercise 02](02-give-it-hands.md) fixes.

---

## What You Have

```
✅  The agent loop (while True + API call + tool execution)
✅  One tool (run_python)
❌  Multiple tools (file ops, shell, HTTP)
❌  Memory (state between sessions)
❌  Verification (checking its own work)
```

→ [Next: Give It Hands](02-give-it-hands.md)
