# The 100th Tool Call

The hardest problem in agent harnesses isn't intelligence. It's durability.

---

## The Problem

A model might be smart enough to solve a hard puzzle in one or two tries. But ask it to follow instructions correctly after its 100th tool call in a session and something quietly breaks. Not dramatically — the model doesn't crash or refuse. It just starts to drift. It forgets a constraint it was following. It repeats work it already did. It loses the thread of a multi-step plan.

This is the 100th Tool Call Problem. Not because it happens at exactly 100, but because degradation is inevitable once the task outgrows a single context window.

---

## Why It Happens

The context window is finite. A 200K token window sounds like a lot until you're making real tool calls. Each call adds the request, the response, and the model's reasoning about it. A complex task might use 100+ tool calls. Each one adds hundreds or thousands of tokens.

Eventually, compaction kicks in. Old context gets summarized to make room. The summary captures the gist but loses the detail. The model "knows" what happened but loses the texture of *how* it happened.

Semantic similarity retrieval (vector databases) helps for recall — finding relevant past information. But it doesn't help for coherence — maintaining a consistent plan across many steps.

The result: agents that work brilliantly for 20 minutes and then slowly, silently deteriorate.

---

## What People Have Tried

**Filesystem-as-memory.** Write key state to files. Read them back when needed. This is what Manus and OpenAI's Codex team converged on. It works because files are outside the context window — they persist without being compacted. But the agent has to know *when* to write and *what* to read, which is itself a judgment call that degrades over long sessions.

**Structured progress tracking.** JSON files that track task state: what's done, what's in progress, what's next. The agent reads this on every turn. Anthropic's team found that JSON worked better than Markdown for this because agents are less likely to accidentally edit structured data.

**Subagents with fresh context.** Delegate subtasks to specialist agents that start with clean context windows. Only results flow back to the parent. This prevents context pollution but introduces a new problem: the parent has to maintain coherence across delegations, which is itself a context management challenge.

**Hierarchical memory.** Short-term (context window) + medium-term (session files) + long-term (vector database). The harness manages what lives where and promotes/demotes information between layers. This mirrors human memory architecture but the transitions are lossy.

**Context compaction with priorities.** Not all context is equally important. Some harnesses tag context with priority levels and compact low-priority content first. Tool outputs get compressed before reasoning traces. Intermediate results get compressed before final conclusions.

---

## What Nobody Has Solved

**Graceful degradation detection.** How does the harness know when the agent is starting to drift? The model doesn't announce "I'm losing coherence." It just starts making subtly worse decisions. Detecting this requires meta-reasoning about reasoning quality, which is itself subject to the same degradation.

**Optimal compaction.** What should be kept and what should be summarized? This is a compression problem with no objective function. The "right" compression depends on what the agent will need next, which is unknowable at compaction time.

**Cross-session continuity.** A session ends. A new one begins. The new session loads state files and rules. But something is always lost in the transition — the nuance of why a particular approach was chosen, the dead ends that were explored, the implicit constraints that were learned through trial rather than written down.

**Verification of long-horizon plans.** A coding agent can verify each step (run tests). But verifying that a 50-step plan is still on track requires understanding the plan's intention, not just its current state. Intention is the first thing compaction loses.

---

## Why This Matters

If agents can't maintain coherence past a threshold, then the harness pattern has a ceiling. Tasks that take more than [threshold] steps can't be fully delegated. The human has to re-enter the loop periodically to re-orient the agent.

This is where we are right now. Every production harness — Claude Code, Codex, Manus — runs into this wall. The engineering response is to push the wall further out (bigger context windows, better compaction, smarter memory management). But the wall exists.

The question: is this a temporary engineering limitation that better models and better harnesses will dissolve? Or is it a fundamental property of stateless inference that requires a different architecture entirely?

---

## Tonight

If you build something tonight that runs for more than ~30 tool calls, you'll feel this. Your agent will start strong and gradually lose precision. That's not a bug in your harness — it's the frontier.

Notice where it happens. Notice what the agent forgets first. Notice whether filesystem-as-memory helps. These observations are the raw material for the next generation of harness engineering.
