# Vibe Coding Nights: Agent Harnesses

Coding agents are the status quo. Stripe ships 1,300 PRs a week with zero hand-typed code. OpenAI built a million-line codebase with three engineers and an agent harness. Claude Code scored 78% on CORE-Bench where the same model in a different scaffold scored 42%. The question of whether agents can write and run code is settled.

The question that isn't settled: can they do anything else?

Almost every harness that exists today is for software engineering — and for good reason. Code is uniquely verifiable. You write a function, run the tests, get a binary signal: it works or it doesn't. That tight feedback loop is what makes harness engineering possible. The agent acts, the environment responds with ground truth, and the harness accumulates the difference as institutional knowledge.

But the domains that would benefit most from agency are the ones where that loop doesn't close cleanly. A self-driving lab at Berkeley ran for 17 continuous days synthesizing new materials — but 42% of experiments in Sakana's AI Scientist failed due to errors the agent couldn't catch. PagerDuty's incident response agents cut resolution times in half — but Gartner predicts 40% of agentic AI projects will be canceled by 2027 because the feedback loops outside code are slower, noisier, and more expensive to close. Harvey AI reached $100M ARR writing legal briefs — but no one has built the equivalent of `pytest` for a contract clause.

The harness pattern works. The open problem is verification in domains where there is no compiler.

Tonight you learn the pattern by building it for code — then you push it somewhere the loop hasn't been closed yet.

---

## The Pattern

In February 2026, Mitchell Hashimoto [named the practice](https://mitchellh.com/writing/my-ai-adoption-journey): every time an agent fails, you engineer the environment so it can never fail that way again. Days later, OpenAI [published the playbook](https://openai.com/index/harness-engineering/): mechanical enforcement over documentation, constrain the solution space, give the agent eyes. The same month, the CORE-Bench result proved the thesis — a 36-point swing from scaffold alone, same model weights.

A harness is everything around the model that isn't the model. The operating system to the model's CPU.

It has five components:

1. **The Loop** — reason, act, observe, repeat
2. **Tool Dispatch** — intercept intent, execute it in the real world, return the result
3. **Context Management** — decide what the model sees at each step
4. **Memory** — persist state across sessions so the agent can resume
5. **Verification** — the agent checks its own work; failures become permanent rules

Every production harness implements these. Claude Code, Codex, Manus, Stripe's Minions. The architecture has converged. What hasn't converged is *what you point it at*.

### What the bubble is missing

The AI engineering discourse is saturated with coding agents, MCP integrations, and AGENTS.md files. [ETH Zurich showed](https://arxiv.org/abs/2502.16903) that auto-generated context files actually reduce task success by 2-3% while increasing cost by 20% — the community is optimizing a solved surface. Meanwhile:

- **Scientific agents** need coherence over weeks and months. Current models achieve ~2 hours 40 minutes at 50% success. The self-driving labs that work (A-Lab, Coscientist, ChemCrow) all close the loop through physical instruments, not text.
- **Operational agents** work when the task is specific and high-frequency (incident triage, shipment tracking). They fail when asked to operate broadly because the verification signal is delayed and ambiguous.
- **Bureaucratic agents** are quietly transformative — the FDA deployed agentic AI agency-wide in December 2025 — but the pattern is "AI-assisted human," not autonomous agent, because regulations require human-in-the-loop by law.
- **Multi-agent coordination** has a 36.9% failure rate from coordination breakdowns alone (UC Berkeley's MAST taxonomy, 1,642 execution traces). The bottleneck isn't single-agent capability. It's agents working together.

The common thread: verification. In code, you run tests. In science, you run experiments. In ops, you check if the system recovered. In law, you check if it passes regulatory review. Every domain has a verification signal — it's just slower, noisier, and more expensive than `exit 0`. The harness engineer's job is to find it, close the loop around it, and make the agent's failures accumulate into the system's intelligence.

That's what tonight is about.

---

## Three Tracks

### [Track 1: Bare Metal](1-bare-metal/)
Build a harness from nothing. ~100 lines of Python. A while loop, an API call, a tool dispatcher, a file that accumulates rules. You'll understand what every production harness — from Claude Code to Stripe's Minions — is actually doing under the hood.

### [Track 2: The SDK](2-the-sdk/)
The Claude Agent SDK is the production harness that powers Claude Code, exposed as a library. Map every piece back to what you built in Track 1. Then extend it: MCP servers for pluggable tools, subagents for context isolation, hooks for mechanical enforcement.

### [Track 3: The Frontier](3-the-frontier/)
The pattern works for code. Now point it somewhere the loop hasn't been closed. Research agents that interact with real data. Ops agents that verify against live systems. Domain agents where "the tests pass" doesn't exist and you have to invent the verification signal yourself.

---

## Setup

See [shared/setup.md](shared/setup.md) for prerequisites and authentication.

**Track 1** needs only `pip install anthropic` — you're building from scratch.

**Tracks 2–3** need the Claude Agent SDK: `pip install claude-agent-sdk`

---

## How to Use This Repo

Clone it. Pick a track. Build.

**New to agents?** Start at Track 1. You'll understand the pattern by building it from scratch.

**Know the pattern, want the production version?** Start at Track 2. The SDK maps directly to what Track 1 teaches.

**Here to push the frontier?** Go straight to Track 3. Bring a domain where verification is hard and the loop isn't closed.

The tracks are composable. Track 1 makes Track 2 legible. Tracks 1 + 2 make Track 3 possible.

---

## License

MIT
