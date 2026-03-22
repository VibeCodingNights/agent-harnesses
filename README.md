# Vibe Coding Nights: Agent Harnesses

Your agent can write code. Can it run it?

Right now, most AI workflows dead-end at text generation. The agent writes a function, hands it back to you, and waits. It can't execute what it wrote. It can't call an API to check if it worked. It can't remember what it learned yesterday.

A harness is what closes that loop.

Execution sandboxes, tool calls, persistent memory — the infrastructure that turns a chatbot into something that actually does things.

Tonight we build harnesses. You'll wire up agents that can run their own code, reach into external services, and hold state across sessions. Vector databases, sandboxed execution, tool-use patterns — hands on, from scratch.

No prior experience with harnesses required. If you've been vibe coding and hit the wall where your agent can't *do* anything — that's exactly why this night exists.

---

## The Concept

A harness is everything around the model that isn't the model.

Think of it like a computer:
- **The model is the CPU.** Raw processing power. Text in, text out.
- **The context window is RAM.** Volatile working memory. Limited. Precious.
- **The harness is the operating system.** It manages what the CPU sees, gives it tools to interact with the world, persists state to disk, and recovers from crashes.

Same model, different harness, dramatically different results. On the CORE benchmark, the same Claude model scored 78% with Claude Code's harness and 42% with a different one. The model didn't change. The infrastructure did.

The term crystallized in February 2026 when Mitchell Hashimoto named the practice of building these systems "harness engineering" — the idea that every time an agent fails, you engineer the environment so it can never fail that way again. Days later, OpenAI published how a three-engineer team used harness engineering to produce a million-line codebase with zero hand-typed code.

The pattern has five components:

1. **The Loop** — reason → act → observe → repeat
2. **Tool Dispatch** — intercept the agent's intent, execute it in the real world, return the result
3. **Context Management** — decide what the model sees at each step
4. **Memory** — persist state across sessions so the agent can resume
5. **Verification** — the agent checks its own work; failures become permanent rules

Every harness implements these five things. Claude Code does it. Codex does it. Manus does it. Tonight you do it.

---

## Three Tracks

### [Track 1: Bare Metal](1-bare-metal/)
Build a harness from nothing. A while loop, an API call, a tool dispatcher, a file that accumulates rules. ~100 lines of Python. You'll understand what every production harness is actually doing under the hood.

### [Track 2: The SDK](2-the-sdk/)
The Claude Agent SDK is the production harness that powers Claude Code — exposed as a library. Map every piece back to what you built in Track 1. Then extend it: MCP servers, subagents, hooks.

### [Track 3: The Frontier](3-the-frontier/)
The harness pattern is domain-general, but almost every harness that exists today is for coding. Tonight you point it at something else. Research, ops, data pipelines, whatever you brought.

---

## Setup

See [shared/setup.md](shared/setup.md) for prerequisites and API key configuration.

**Track 1** needs only `pip install anthropic` — you're building from scratch.

**Tracks 2–3** need the Claude Agent SDK: `pip install claude-agent-sdk`

---

## How to Use This Repo

Clone it. Pick a track. Build.

If you're new to agents, start at Track 1. You'll understand the concept by building it.

If you've used Claude Code or Cursor and want to understand what's underneath, start at Track 2.

If you already know the pattern and want to push it somewhere new, go straight to Track 3.

The tracks are self-contained but composable. Track 1 makes Track 2 legible. Tracks 1 + 2 make Track 3 possible.

---

## License

MIT
