# Track 1: Bare Metal

Build a harness from nothing.

Not because you'll use this in production. Because once you've built one, you'll understand what every production harness — Claude Code, Codex, Manus, Cursor — is actually doing. You'll know where they make tradeoffs. You'll know what's missing from yours.

By the end of this track you'll have a ~100-line Python harness that:
- Calls an LLM in a loop
- Lets the agent execute its own tool calls (shell commands, file operations, HTTP requests)
- Persists state to the filesystem between runs
- Checks its own work and turns failures into permanent rules

That's the whole pattern. Everything else is optimization.

---

## The Exercises

Each exercise adds one capability. By exercise 4 you have a working harness.

| Exercise | What You Build | The Concept |
|----------|---------------|-------------|
| [01 — Close the Loop](exercises/01-close-the-loop.md) | While loop + API call + code execution | The agent loop |
| [02 — Give It Hands](exercises/02-give-it-hands.md) | Tool dispatcher: files, shell, HTTP | Tool dispatch |
| [03 — Give It Memory](exercises/03-give-it-memory.md) | State that survives between sessions | Persistence |
| [04 — Teach It to Check](exercises/04-teach-it-to-check.md) | Verification + failure → rule pipeline | Harness engineering |

---

## Before You Start

You need:
- Python 3.10+
- An Anthropic API key (see [setup](../shared/setup.md))
- `pip install anthropic`

That's it. No frameworks. No SDKs. That's the point.

---

## Reference

After completing the exercises (or if you get stuck), the [complete minimal harness](reference/minimal-harness.py) shows all four concepts integrated into a single file.

---

## Read First

Start with [the-pattern.md](the-pattern.md) to understand the five components. Then do the exercises. The pattern document is short — it's a map, not a textbook.
