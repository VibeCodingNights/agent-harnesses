# Exercise 04: Teach It to Check

An agent that can't verify its own work is just generating hopefully-correct output.

---

## The Problem

Ask your agent to write a function. It writes one. Is it correct? The agent doesn't know. *You* have to read it, test it, decide. You are the verification layer.

Harness engineering is the practice of removing yourself from that loop. The agent checks its own work. When it fails, the failure becomes a permanent rule so it never fails the same way twice.

---

## Step 1: Prompt for Verification

The cheapest verification: tell the agent to check its own work in the system prompt.

```python
system_prompt += """

## Verification Protocol
After completing any task:
1. Re-read what you produced (read the file, check the output)
2. If you wrote code, run it and confirm it works
3. If you modified files, list them and verify contents
4. If something failed, diagnose why, fix it, and add a rule to prevent it

Never say "done" without verifying."""
```

This alone makes a meaningful difference. The agent now has an explicit verify step in its loop.

---

## Step 2: Structural Verification

Prompting helps. Mechanical enforcement is better. Add a verification tool:

```python
{
    "name": "verify",
    "description": "Run a verification check. Provide a command that should succeed (exit code 0) if the work is correct. If it fails, the agent should diagnose and fix the issue.",
    "input_schema": {
        "type": "object",
        "properties": {
            "description": {"type": "string", "description": "What you're verifying"},
            "command": {"type": "string", "description": "Shell command that returns 0 on success"}
        },
        "required": ["description", "command"]
    }
}
```

```python
def verify(description: str, command: str) -> str:
    result = subprocess.run(
        command, shell=True,
        capture_output=True, text=True, timeout=30,
    )
    passed = result.returncode == 0
    status = "✅ PASSED" if passed else "❌ FAILED"
    output = f"Verification: {description}\n{status}\n"
    if result.stdout:
        output += f"stdout: {result.stdout[:500]}\n"
    if result.stderr:
        output += f"stderr: {result.stderr[:500]}\n"
    return output

TOOL_DISPATCH["verify"] = lambda args: verify(args["description"], args["command"])
```

Now the agent can run `verify(description="prime function works", command="python3 -c 'from prime import is_prime; assert is_prime(17); assert not is_prime(4)'")` and get a pass/fail signal it can act on.

---

## Step 3: The Failure → Rule Pipeline

This is the core of harness engineering. When verification fails, the agent should:
1. Diagnose what went wrong
2. Fix the immediate issue
3. Add a permanent rule so this class of failure is prevented in all future sessions

You already have the `add_rule` tool from exercise 03. Now wire them together in the system prompt:

```python
system_prompt += """

## Failure Protocol
When a verification check fails:
1. Read the error output carefully
2. Diagnose the root cause (not just the symptom)
3. Fix the immediate issue
4. Use add_rule to create a permanent rule that prevents this class of failure
5. Re-run the verification to confirm the fix

Rules should be general, not specific to one instance.
Bad rule: "Don't forget the return statement in is_prime"
Good rule: "Always include explicit return statements — verify function outputs before reporting success"
"""
```

---

## Step 4: Watch It Learn

Run this:

```python
run_agent("""
Create a Python module called 'mathutils.py' with functions for:
- factorial(n)
- fibonacci(n) 
- is_prime(n)

Write tests in 'test_mathutils.py'. Run the tests. 
If any fail, fix them and add rules to prevent similar failures.
""")
```

Watch the agent:
1. Write the module
2. Write the tests
3. Run the tests
4. Encounter failures (it often will — edge cases, off-by-one errors)
5. Read the error output
6. Fix the code
7. Add rules to `.harness/RULES.md`
8. Re-run tests to confirm

Now run a *different* task. The rules from the first run carry forward. The agent starts with accumulated wisdom.

---

## What You've Built

Look at your `.harness/` directory:

```
.harness/
├── state.json       # where the agent left off
└── RULES.md         # accumulated wisdom from past failures
```

That's a harness. State persistence + institutional knowledge + verification. Read `RULES.md` — it's a document the agent wrote about its own failure modes. Each line corresponds to something that went wrong and was permanently fixed.

This is what Mitchell Hashimoto's `AGENTS.md` file looks like in Ghostty. This is what OpenAI's `docs/` directory looks like in their Codex experiment. This is the pattern.

---

## The Full Picture

Go look at your code. You have:

```
✅  The agent loop (while True + API call)
✅  Tool dispatch (dictionary of functions)
✅  Multiple tools (bash, files, HTTP, notes, rules, verify)
✅  Session state (state.json)
✅  Institutional knowledge (RULES.md)
✅  Verification (verify tool + failure protocol)
✅  Failure → rule pipeline (harness engineering)
```

That's ~100 lines of actual logic. That's a harness.

The [reference implementation](../reference/minimal-harness.py) shows all of this integrated cleanly. Compare it to what you built — it should look familiar.

---

## What's Missing

Your harness works. But it's fragile in ways that matter:

- **No context management.** Long tasks will exhaust the context window. Production harnesses compact old context automatically.
- **No sandboxing.** The agent can run anything. Production harnesses isolate execution.
- **No subagents.** Complex tasks benefit from specialist agents with isolated context.
- **No semantic memory.** The agent can read its notes, but can't search past interactions by meaning.
- **No MCP.** Your tools are hardcoded. Production harnesses use a protocol so tools are pluggable.

Track 2 shows you how the Claude Agent SDK solves all of these. And you'll understand *why* each piece exists — because you just felt the gaps yourself.

→ [Next: Track 2 — The SDK](../../2-the-sdk/)
