# Exercise: Research Agent

An agent that doesn't just search — it builds and maintains a knowledge structure.

---

## The Concept

Most "research agents" do a web search and summarize the results. That's not research. That's a search engine with extra steps.

Real research is iterative. You find a source. It changes your understanding. Your changed understanding tells you what to search next. You maintain a working model of the field that evolves as you learn more.

Tonight you build an agent that does this: search → read → update a structured knowledge file → identify gaps → search again.

---

## The Harness

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

RESEARCH_PROMPT = """
You are a research agent. Your job is to build and maintain a structured knowledge file.

## Your Process
1. Read the current state of research.md (if it exists)
2. Identify the most important gap in current knowledge
3. Search the web to fill that gap
4. Update research.md with what you learned — cite sources, note contradictions
5. At the end of each cycle, write a "next questions" section

## research.md Format
Use this structure:
- **Topic**: The research question
- **Key Findings**: Numbered findings with source attribution
- **Contradictions**: Where sources disagree
- **Confidence**: High/Medium/Low for each finding
- **Open Questions**: What you still don't know
- **Next Steps**: What to search next

## Rules
- Never delete findings from previous sessions — annotate them as outdated if needed
- Mark the date/time of each update
- If two sources contradict, note both and your assessment of which is more credible
- Distinguish between facts, claims, and your own synthesis
"""

async def research(question: str):
    async for event in query(
        prompt=f"Research this question: {question}",
        options=ClaudeAgentOptions(
            system_prompt=RESEARCH_PROMPT,
            allowed_tools=["Read", "Write", "Edit", "Bash", "WebSearch", "WebFetch"],
        ),
    ):
        if hasattr(event, "result"):
            print(event.result)

asyncio.run(research("What are the most promising approaches to extending human healthspan as of 2026?"))
```

---

## What Makes This a Harness, Not a Script

The research.md file is memory. It persists between runs.

Run the agent once: it searches, builds the initial knowledge file.

Run it again with a related question: it reads the existing file, identifies gaps, and *extends* rather than starts over.

Run it a third time: the knowledge file is richer. The agent's searches are more targeted because it knows what it already knows.

This is the harness engineering loop applied to research: the accumulated artifact (research.md) makes each subsequent run more effective.

---

## Make It Yours

Change the question. Change the output format. Add an MCP server that connects to a specific data source. Build a research agent for your actual domain:

- **Academic research**: Search arxiv, maintain a literature review file
- **Market research**: Search for competitors, pricing, market size
- **Technical evaluation**: Compare tools/frameworks with structured criteria
- **Investigative**: Follow threads across sources, note discrepancies

The pattern is the same. The domain changes. The harness adapts.

---

## The Verification Problem

Notice what's hard here: how do you verify research quality?

In code, tests pass or fail. In research, "good" is subjective. The agent can check for internal consistency (do the findings contradict each other?), completeness (are there obvious gaps?), and source quality (is this a primary source or an aggregator?). But it can't check for truth the way a test suite can.

This is the frontier. Verification in ambiguous domains is an open problem. Your harness can make it better (structured output, confidence ratings, source tracking) but it can't make it mechanical.
