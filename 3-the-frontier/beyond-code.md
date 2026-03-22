# Beyond Code

The harness pattern was discovered in coding because coding has the best feedback loop on earth. But the pattern isn't about code. It's about closing loops.

Here's where loops are waiting to be closed.

---

## The Landscape

### Research & Analysis

**The loop**: hypothesize → search → read → synthesize → identify gaps → repeat

**What exists**: RAG pipelines, search-and-summarize scripts. These aren't harnesses. They're one-shot retrieval. A real research harness maintains an evolving knowledge structure, tracks what it's already learned, identifies contradictions between sources, and knows what to search next based on what's missing.

**What's hard**: Verification. How do you know research is *good*? Source quality is assessable (primary vs. aggregator, peer-reviewed vs. blog). Internal consistency is checkable. But truth isn't mechanically verifiable the way test suites are. The feedback loop is slower and fuzzier.

**What you'd build**: An MCP server wrapping search APIs + a filesystem-based knowledge structure (research.md) that accumulates across sessions. See [the research agent exercise](exercises/research-agent.md).

---

### Operations & Infrastructure

**The loop**: monitor → detect anomaly → diagnose → take action → verify recovery

**What exists**: PagerDuty, Datadog, runbooks that humans follow. Auto-scaling that's rule-based. These are pieces of a harness but not one — there's no agent reasoning about the situation, choosing between possible actions, and learning from outcomes.

**What's hard**: Blast radius. A coding agent that writes bad code can be reverted. An ops agent that restarts the wrong service or scales down at peak load causes real outages. The safety hooks matter more here than anywhere.

**What you'd build**: MCP servers wrapping monitoring APIs (Datadog, Grafana) + deployment tools (Kubernetes, Terraform) + incident management (PagerDuty, Linear). A runbook file that's the ops equivalent of CLAUDE.md. Aggressive pre-tool hooks that block high-risk actions without human confirmation.

---

### Data Pipelines

**The loop**: ingest → validate → transform → load → verify quality

**What exists**: dbt, Airflow, Great Expectations — pipeline tools that are declarative and scheduled. But when something breaks, a human debugs it. When schema drifts, a human updates the models.

**What's hard**: Data pipelines are long-running. A coding task takes minutes. A pipeline task might involve waiting for upstream data that arrives on someone else's schedule. The agent needs to be durable across hours, not minutes.

**What you'd build**: MCP servers wrapping database connections + dbt CLI + data quality tools. The agent monitors for schema drift, proposes fixes, tests them against sample data, and applies them. The verification signal is data quality metrics.

---

### Design & Creative

**The loop**: generate → render/preview → critique → refine

**What exists**: This was our [Design & Interaction night](https://github.com/frontier-makerspace/vibe-coding-night-design-interaction). Agents that can screenshot their own UI output and iterate. Figma MCP. But the harness is still primitive — the critique step relies on the model's aesthetic judgment, which is inconsistent.

**What's hard**: Verification is subjective. "Does this look good?" isn't a question with a binary answer. You can mechanize some checks (accessibility contrast ratios, layout consistency, responsive breakpoints) but taste remains human.

**What you'd build**: Playwright MCP for screenshots + design system rules in CLAUDE.md + automated accessibility checks as verification hooks. The subjective part stays with you. The mechanical parts get harnessed.

---

### Robotics & Physical Systems

**The loop**: perceive → plan → act → sense → adjust

**What exists**: ROS (Robot Operating System), reinforcement learning environments, sim-to-real pipelines. These are mature but not LLM-native. The agent harness pattern maps cleanly: perception as context, motor commands as tool calls, sensor readings as observations.

**What's hard**: Latency. A coding agent can afford a 2-second API call per turn. A robot needs to react in milliseconds. The current agent loop (LLM inference per turn) is too slow for real-time control. Harnesses work for high-level planning ("navigate to the kitchen, pick up the cup") but not low-level control ("adjust joint angle by 3 degrees").

**What you'd build**: MCP server wrapping ROS topics/services or serial interfaces. High-level planner as the agent; low-level control stays with traditional controllers. The harness handles the planning loop; the robot handles the control loop.

---

### Bureaucratic & Institutional Navigation

**The loop**: understand requirements → prepare documents → submit → track status → respond to requests → repeat

**What exists**: Almost nothing. Government filing systems, permitting processes, regulatory compliance — these are environments with well-defined state machines but terrible interfaces. The "API" is often a PDF form, a phone tree, or a portal built in 2004.

**What's hard**: The interfaces. Every other domain on this list has APIs or at least command-line tools. Institutional systems often require browser automation (computer use), OCR on scanned documents, and tolerance for multi-day feedback loops where you submit something and wait weeks for a response.

**What you'd build**: Browser automation via computer use tool + document parsing tools + a state tracker that models the bureaucratic process as a graph (filed → pending → approved/rejected → next step). The verification signal is: did the status change? Did the response match expectations?

---

### Organizational Operations

**The loop**: receive request → gather context across systems → take action → notify stakeholders → verify

**What exists**: Individual tool integrations (Slack bots, email filters, Zapier automations). But nothing that reasons across the full organizational context — reading a Slack thread, checking the project plan in Notion, updating the ticket in Linear, and emailing the client, all as one coherent workflow.

**What's hard**: State is distributed across systems that don't talk to each other. The "context" for an organizational decision lives in Slack, email, Google Docs, Linear, and someone's head. MCP helps (connect multiple servers) but the context management problem is extreme.

**What you'd build**: MCP servers for Slack, Gmail, Notion, Linear, Google Calendar — all connected to one agent. A CLAUDE.md that encodes organizational conventions ("when a client emails about timeline, check the Linear project first, then update the client with realistic dates"). Verification: did all systems get updated consistently?

---

## The Meta-Pattern

Every domain on this list has the same shape: a loop that currently requires a human to close it. The harness closes the loop. The specific tools change (compilers become APIs, test suites become health checks, editors become form fillers). But the pattern — loop, dispatch, context, memory, verification — is invariant.

The domains that get harnesses first are the ones where:
1. The feedback loop is fastest
2. The verification signal is clearest
3. The tools already have programmatic interfaces
4. The blast radius of mistakes is smallest

Code scored 4/4. That's why it went first. Each domain you move into trades away one or more of these properties. That's what makes it harder — and what makes it the frontier.
