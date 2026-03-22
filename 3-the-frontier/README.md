# Track 3: The Frontier

Almost every harness that exists today is for coding.

Claude Code. Codex. Cursor. Manus. The pattern was discovered in code because code has the tightest feedback loop: write → execute → observe error → fix. The loop closes in seconds. Verification is mechanical (tests pass or they don't).

But the pattern is domain-general. The five components — loop, tool dispatch, context, memory, verification — apply to anything where an agent needs to act in the world and check its work.

Tonight you point the harness at something that isn't code.

---

## The Exercises

| Exercise | What You Build | The Domain |
|----------|---------------|-----------|
| [Research Agent](exercises/research-agent.md) | Agent that searches, reads, synthesizes, and maintains an evolving knowledge file | Research & analysis |
| [Ops Agent](exercises/ops-agent.md) | Agent that monitors services, detects issues, and takes corrective action via MCP | Operations & infrastructure |
| [Bring Your Own](exercises/bring-your-own.md) | Your domain, your harness | Whatever you came here for |

---

## The Question

Code harnesses work because:
- The feedback loop is fast (seconds)
- The verification signal is binary (tests pass/fail, code compiles/doesn't)
- The environment is fully digital (files, APIs, terminals)
- The tools already exist (editors, compilers, test frameworks)

What happens when you move to a domain where:
- The feedback loop is slow (days, weeks)
- The verification signal is ambiguous (is this research summary good?)
- The environment is partially physical or institutional
- The tools don't exist yet

These are real constraints. They're also the reason those domains don't have harnesses yet — and the reason building one is interesting.

---

## Read the Provocations

After (or instead of) building, sit with the questions:

- [What Can't Be Harnessed?](provocations/what-cant-be-harnessed.md)
- [The 100th Tool Call](provocations/the-100th-tool-call.md)

These aren't rhetorical. They're the open problems in the field right now.
