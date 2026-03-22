# Track 2: The SDK

You built a harness from scratch. Now see the production version.

The Claude Agent SDK is the same harness that powers Claude Code — exposed as a library. It implements everything you built in Track 1, plus the things you felt were missing: context compaction, subagents, MCP, hooks, sandboxing, session management.

The goal of this track isn't to learn the SDK's API surface. It's to understand *why each piece exists* — because you already felt the gaps yourself.

---

## The Exercises

| Exercise | What You Build | Maps To |
|----------|---------------|---------|
| [01 — First Agent](exercises/01-first-agent.md) | Hello world with the SDK | Your `while True` loop |
| [02 — MCP in 30 Minutes](exercises/02-mcp-in-30-min.md) | Build and connect an MCP server | Your `TOOL_DISPATCH` dictionary |
| [03 — Subagents](exercises/03-subagents.md) | Parent agent delegates to specialists | Nothing you built (this is new) |
| [04 — Hooks and Rules](exercises/04-hooks-and-rules.md) | Intercept tool calls, enforce constraints | Your verification + rules file |

---

## Before You Start

Read [anatomy.md](anatomy.md) first. It maps every SDK concept to what you built in Track 1. If you skipped Track 1, anatomy.md still works — but you'll understand it better if you've felt the gaps yourself.

You need:
- Claude Code CLI installed and authenticated (see [setup](../shared/setup.md))
- A Claude subscription (Pro, Max, Teams, Enterprise) **or** an Anthropic API key
- Claude Agent SDK installed (`pip install claude-agent-sdk`)
- Node.js 18+ (for MCP server exercise)

---

## The Key Insight

The Claude Agent SDK scored 78% on the CORE benchmark. Smolagents with the same model scored 42%. The model was identical. The harness was the variable.

This is the claim: **infrastructure around the model matters as much as the model itself.** Track 1 showed you why. Track 2 shows you what a battle-tested version of that infrastructure looks like.
