# Exercise: Ops Agent

An agent that monitors, diagnoses, and acts on operational issues.

---

## The Concept

Ops work follows the agent loop naturally: observe the system → detect anomalies → diagnose → take corrective action → verify the fix. But nobody's built the harness for it.

The tools are APIs: monitoring dashboards, log aggregators, deployment pipelines, databases. The verification is: did the metric recover? Is the error rate back to normal?

Tonight you build an ops agent that watches a service and responds to issues.

---

## A Simulated Environment

We'll simulate a service so you can build the harness without needing real infrastructure. Create a mock service:

```python
# mock_service.py — simulates an unhealthy service
import json
import random
from pathlib import Path

STATUS_FILE = Path("service_status.json")

def generate_status():
    """Simulate a service that occasionally degrades."""
    healthy = random.random() > 0.3
    return {
        "service": "api-gateway",
        "status": "healthy" if healthy else "degraded",
        "latency_ms": random.randint(50, 200) if healthy else random.randint(800, 3000),
        "error_rate": round(random.uniform(0, 0.02), 4) if healthy else round(random.uniform(0.1, 0.5), 4),
        "memory_pct": random.randint(40, 70) if healthy else random.randint(85, 98),
        "active_connections": random.randint(100, 500),
        "last_deploy": "2026-03-20T14:30:00Z",
    }

if __name__ == "__main__":
    status = generate_status()
    STATUS_FILE.write_text(json.dumps(status, indent=2))
    print(json.dumps(status, indent=2))
```

And a mock MCP server that wraps it:

```python
# ops_mcp_server.py
from mcp.server.fastmcp import FastMCP
import json
import subprocess
from pathlib import Path

mcp = FastMCP("ops-tools")

@mcp.tool()
def check_service_health(service_name: str) -> str:
    """Check the current health status of a service."""
    subprocess.run(["python3", "mock_service.py"])
    status = json.loads(Path("service_status.json").read_text())
    return json.dumps(status, indent=2)

@mcp.tool()
def get_recent_logs(service_name: str, lines: int = 20) -> str:
    """Get recent log entries for a service."""
    # Simulate logs
    import random
    logs = []
    for _ in range(lines):
        level = random.choice(["INFO", "INFO", "INFO", "WARN", "ERROR"])
        messages = {
            "INFO": "Request processed successfully",
            "WARN": "Response time exceeded 500ms threshold",
            "ERROR": "Connection timeout to downstream service",
        }
        logs.append(f"[{level}] {messages[level]}")
    return "\n".join(logs)

@mcp.tool()
def restart_service(service_name: str) -> str:
    """Restart a service. Returns the new status."""
    # Simulate restart with high chance of recovery
    import random
    recovered = random.random() > 0.2
    status = "healthy" if recovered else "degraded"
    return f"Service {service_name} restarted. New status: {status}"

@mcp.tool()
def scale_service(service_name: str, replicas: int) -> str:
    """Scale a service to the specified number of replicas."""
    return f"Scaled {service_name} to {replicas} replicas."

@mcp.tool()
def create_incident(title: str, severity: str, description: str) -> str:
    """Create an incident ticket."""
    Path("incidents/").mkdir(exist_ok=True)
    from datetime import datetime
    incident = {"title": title, "severity": severity, "description": description, "created": datetime.now().isoformat()}
    filename = f"incidents/INC-{datetime.now().strftime('%Y%m%d%H%M%S')}.json"
    Path(filename).write_text(json.dumps(incident, indent=2))
    return f"Incident created: {filename}"

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

---

## The Agent

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

OPS_PROMPT = """
You are an ops agent monitoring services.

## Runbook
1. Check service health
2. If degraded:
   a. Check recent logs for root cause indicators
   b. If memory > 90%: scale up by 2 replicas
   c. If error_rate > 0.1: restart the service
   d. If latency > 1000ms: check downstream dependencies
3. After taking action, re-check health to verify recovery
4. If still degraded after 2 attempts: create an incident
5. Log all actions to ops_log.md with timestamps

## Rules
- Never restart more than twice without creating an incident
- Always verify after taking corrective action
- Document what you tried and what worked in ops_log.md
"""

async def main():
    async for event in query(
        prompt="Check the health of our api-gateway service and handle any issues you find.",
        options=ClaudeAgentOptions(
            system_prompt=OPS_PROMPT,
            allowed_tools=["Read", "Write", "Edit", "Bash"],
            mcp_servers=[{
                "name": "ops-tools",
                "command": "python3",
                "args": ["ops_mcp_server.py"],
            }],
        ),
    ):
        if hasattr(event, "result"):
            print(event.result)

asyncio.run(main())
```

---

## What's Interesting Here

The ops agent follows the exact same pattern as a coding agent: observe → diagnose → act → verify. But the domain tools are different (health checks instead of test suites, restarts instead of code edits) and the runbook replaces the CLAUDE.md.

The runbook is the harness's institutional knowledge for this domain. It encodes operational wisdom: when to escalate, when to retry, what to check first. Just like a CLAUDE.md grows with coding rules, an ops runbook grows with operational lessons.

Run it a few times. Watch the `ops_log.md` file accumulate operational history. That file is the agent's memory — the shift handoff for the next run.

---

## Take It Further

- Add a hook that blocks the agent from restarting production services without confirmation
- Connect a real monitoring API via MCP (Datadog, Grafana, PagerDuty all have APIs)
- Build a runbook that evolves: the agent adds lessons learned after each incident
- Wire it to run on a cron schedule — the agent checks health every 5 minutes
