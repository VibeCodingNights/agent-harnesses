# The Pattern

Every harness implements five things. The names vary. The shape doesn't.

---

## 1. The Loop

An agent is an LLM in a loop. Not a single prompt-response. A cycle:

```
while not done:
    response = model.generate(context)
    if response.wants_tool_call:
        result = execute_tool(response.tool_call)
        context.append(result)
    else:
        done = True
```

That's it. The model reasons, decides to act, observes the result, and reasons again. This is the ReAct pattern. Every agent framework implements this loop. Tonight you write it by hand.

The loop is what separates a chatbot from an agent. A chatbot answers. An agent *works*.

---

## 2. Tool Dispatch

The model can't actually do anything. It generates text. Sometimes that text is a structured request: "run this shell command," "read this file," "call this API."

The harness intercepts these requests, executes them in the real world, and feeds the results back into the model's context. The model thinks it has hands. The harness *is* the hands.

```
tools = {
    "bash": lambda cmd: subprocess.run(cmd, capture_output=True),
    "read_file": lambda path: open(path).read(),
    "write_file": lambda path, content: open(path, 'w').write(content),
    "http_get": lambda url: requests.get(url).text,
}
```

A tool dispatcher is a dictionary. Key = tool name. Value = function that does the thing. The model never touches external systems directly — the harness is the proxy.

---

## 3. Context Management

The context window is finite. On every turn, the harness decides: what does the model see?

In the simplest case, the full conversation history. But that fills up fast. Agents doing real work can make hundreds of tool calls. Each one adds tokens. Eventually you hit the wall.

Production harnesses solve this with compaction (summarize old context), selective inclusion (only show relevant history), and context windows that know what to forget.

Tonight, you'll feel this limit. Your minimal harness won't handle it gracefully, and that's instructive — it's the exact problem that drives most harness engineering.

---

## 4. Memory

The model has no memory. Every API call starts from zero. The context window is volatile — it exists for one session and disappears.

Memory is anything that survives between sessions:
- **Filesystem:** Write state to a file. Read it on the next run. This is what Manus and OpenAI's Codex team converged on independently.
- **Instruction files:** AGENTS.md / CLAUDE.md — a living document of rules that grows over time.
- **Vector databases:** Embed past interactions, retrieve semantically similar ones.
- **Structured state:** JSON files tracking task progress, completed steps, open questions.

The simplest memory is a text file the agent reads on boot and writes to on shutdown. Start there.

---

## 5. Verification

An unharnessed agent has no way to check its work. It writes code and hopes. It makes a plan and can't tell if it worked.

A harnessed agent verifies:
- **Run tests** on code it wrote
- **Screenshot** a UI it generated and critique it
- **Diff** the filesystem before and after
- **Assert** conditions on API responses

The most important verification pattern comes from Mitchell Hashimoto: **every failure becomes a permanent rule.** The agent makes a mistake. You (or the agent) add a line to the instruction file that prevents that class of mistake forever. The harness accumulates intelligence over time, even though the model never learns.

This is the core of harness engineering: correctness becomes mechanically enforced rather than verbally requested.

---

## How They Compose

```
┌─────────────────────────────────────────┐
│              THE HARNESS                 │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │          THE LOOP               │    │
│  │                                 │    │
│  │   prompt ──► MODEL ──► response │    │
│  │      ▲                   │      │    │
│  │      │    ┌──────────┐   │      │    │
│  │      └────│  CONTEXT  │◄─┘      │    │
│  │           │ MGMT      │         │    │
│  │           └──────────┘         │    │
│  │                │                │    │
│  │         ┌──────▼──────┐        │    │
│  │         │    TOOL      │        │    │
│  │         │  DISPATCH    │        │    │
│  │         └──────┬──────┘        │    │
│  └────────────────┼───────────────┘    │
│                   │                     │
│  ┌────────────────▼───────────────┐    │
│  │    VERIFICATION                 │    │
│  │    did it work? ──► rules file  │    │
│  └────────────────────────────────┘    │
│                                         │
│  ┌────────────────────────────────┐    │
│  │    MEMORY                       │    │
│  │    state files, vector db,      │    │
│  │    instruction files            │    │
│  └────────────────────────────────┘    │
└─────────────────────────────────────────┘
```

Now go build it. Start with [exercise 01](exercises/01-close-the-loop.md).
