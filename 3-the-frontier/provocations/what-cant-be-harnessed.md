# What Can't Be Harnessed?

The harness pattern works when: there's a loop, the agent can act, the world responds with a signal, and the signal is legible.

Where does this break?

---

## When the feedback loop is too slow

A coding agent gets a signal in seconds. A research agent might wait hours for a deep search to yield insight. A regulatory filing agent waits weeks for a government response.

The harness pattern assumes the loop turns fast enough for the agent to iterate within a session. When feedback takes days, the agent can't hold the loop — it has to save state, shut down, and resume later. This is solvable (session persistence, cron-triggered resume), but it changes the character of the work. The agent becomes less of a real-time reasoner and more of a patient state machine.

At what point does the loop become so slow that the harness pattern stops being useful? If the feedback delay is longer than the relevance window of the context, the agent is always starting from a stale understanding.

---

## When the signal is illegible

A test suite returns pass/fail. A health check returns a number. These are legible signals — the agent can reason about them directly.

But some signals aren't legible to a model: the subtle wrongness of a design that technically meets all constraints but doesn't feel right. The political dynamics of a proposal that's logically sound but won't survive a committee. The quality of prose that's grammatically correct but doesn't *land*.

You can proxy these signals (ask the model to self-critique, run automated style checks, measure engagement metrics after the fact). But proxies are lossy. The harness can enforce mechanical constraints. It can't enforce taste.

Is taste the permanent human residual? Or does it get legible to models as they improve?

---

## When the action space is continuous

Tool dispatch works because the action space is discrete: run this command, write this file, call this API. The model chooses from a menu.

But some domains have continuous action spaces: the exact angle of a camera, the precise timing of an animation, the specific force applied by a robotic arm. Discretizing these works (offer a grid of angles) but loses the expressiveness that makes the domain interesting.

Current agent loops are also inherently sequential — one action per turn. Real-time systems that require simultaneous, coordinated, continuous actions (driving, surgery, music performance) can't be decomposed into turn-by-turn tool calls.

---

## When mistakes are irreversible

A coding agent can `git revert`. A file agent can restore from backup. Most digital actions are undoable.

Some aren't. Sending an email. Publishing a post. Executing a financial transaction. Administering a medication. In these domains, the verification step has to happen *before* the action, not after. The harness needs to be a gate, not a feedback loop.

This is solvable (human-in-the-loop hooks, dry-run modes, staging environments). But it changes the pattern. The agent proposes. The harness holds. A human approves. The loop includes a human turn.

At what point does the human-in-the-loop cost eliminate the efficiency gain of having an agent?

---

## When the domain resists formalization

A harness needs structured tools. Tools need interfaces. Interfaces need the domain to be formalized enough that actions can be described as function calls with typed parameters.

Some domains resist this. Therapy. Negotiation. Teaching. Leadership. The "actions" are utterances whose meaning depends entirely on context, relationship, and timing. You can't define a `negotiate(offer: float, tone: str)` tool — the space is too rich, too relational, too dependent on reading the room.

These domains might be assistable by agents (draft suggestions, background research, structured preparation) but the core loop — the act itself — might be permanently human.

---

## When the context is embodied

A coding agent's context is text. It fits in a context window. An architect's context includes the feeling of walking through a space. A chef's context includes the smell of something burning. A musician's context includes the vibration of a string under their fingers.

Multimodal models expand what "context" can include (images, audio, video). But there's a gap between perceiving a photograph of a space and inhabiting it. The harness pattern assumes the relevant context can be digitized and injected. For embodied domains, the digitization is always lossy.

---

## The Productive Question

This isn't a list of reasons to give up. It's a map of where the interesting problems are.

Each of these constraints — slow feedback, illegible signals, continuous actions, irreversible consequences, unformalized domains, embodied context — is a research frontier. Solving any one of them extends the reach of the harness pattern into new territory.

The coding harness didn't exist three years ago. It got built because people ran into these exact constraints in the coding domain and solved them one by one. The same will happen in other domains — slowly, unevenly, and probably starting with the exercises people build tonight.
