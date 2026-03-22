# Exercise 02: MCP in 30 Minutes

Your bare-metal harness had tools hardcoded in a Python dictionary. MCP makes tools pluggable — defined in one process, consumed by another.

Tonight you build an MCP server from scratch and connect it to your agent.

---

## What MCP Actually Is

MCP (Model Context Protocol) is a standard for how agents talk to tools. Think of it as USB-C for agent tools: a universal connector.

Without MCP: you write tool functions inside your agent code. To add a new tool, you edit the agent.

With MCP: tools are defined in separate servers. Your agent connects to them. To add a tool, you point your agent at a new server. No code changes.

The protocol has three parts:
- **Server**: Defines tools and handles execution
- **Client**: The agent harness, which discovers and calls tools
- **Transport**: How they communicate (stdio, HTTP)

---

## Step 1: Build a Server

Install the Python MCP SDK:

```bash
pip install mcp
```

Create `my_mcp_server.py`:

```python
from mcp.server.fastmcp import FastMCP

# Create the server
mcp = FastMCP("my-tools")

@mcp.tool()
def count_words(text: str) -> int:
    """Count the number of words in a text string."""
    return len(text.split())

@mcp.tool()
def reverse_string(text: str) -> str:
    """Reverse a string."""
    return text[::-1]

@mcp.tool()
def read_url_titles(url: str) -> str:
    """Fetch a URL and extract the page title."""
    import requests
    from html.parser import HTMLParser

    class TitleParser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.in_title = False
            self.title = ""
        def handle_starttag(self, tag, attrs):
            self.in_title = tag == "title"
        def handle_data(self, data):
            if self.in_title:
                self.title += data

    resp = requests.get(url, timeout=10)
    parser = TitleParser()
    parser.feed(resp.text)
    return parser.title or "No title found"

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

That's a complete MCP server. Three tools, auto-generated schemas, stdio transport.

---

## Step 2: Connect It to Your Agent

With the Claude Agent SDK, you connect MCP servers through configuration:

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    async for event in query(
        prompt="Count the words in 'the quick brown fox jumps over the lazy dog', then reverse the sentence.",
        options=ClaudeAgentOptions(
            allowed_tools=["Bash", "Read"],
            mcp_servers=[{
                "name": "my-tools",
                "command": "python3",
                "args": ["my_mcp_server.py"],
            }],
        ),
    ):
        if hasattr(event, "result"):
            print(event.result)

asyncio.run(main())
```

The SDK launches your MCP server as a subprocess, discovers its tools, and makes them available to the agent alongside the built-in tools. The agent can now call `count_words`, `reverse_string`, and `read_url_titles` as naturally as it calls `Bash` or `Read`.

---

## Step 3: Build Something Useful

The toy examples above show the pattern. Now build an MCP server for something real.

**Option A: File Analytics Server**
```python
@mcp.tool()
def analyze_csv(path: str) -> str:
    """Read a CSV file and return summary statistics."""
    import csv
    with open(path) as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    return f"{len(rows)} rows, columns: {', '.join(rows[0].keys()) if rows else 'none'}"

@mcp.tool()
def search_files(directory: str, pattern: str) -> str:
    """Search files in a directory for a text pattern. Returns matching lines."""
    import pathlib
    matches = []
    for p in pathlib.Path(directory).rglob("*"):
        if p.is_file():
            try:
                for i, line in enumerate(p.read_text().splitlines()):
                    if pattern.lower() in line.lower():
                        matches.append(f"{p}:{i+1}: {line.strip()}")
            except (UnicodeDecodeError, PermissionError):
                pass
    return "\n".join(matches[:50]) or "No matches"
```

**Option B: API Integration Server**

Build an MCP server that wraps an API you actually use — GitHub, Linear, Notion, a weather API, whatever. The pattern is always the same: `@mcp.tool()` decorator, type-hinted arguments, return a string.

**Option C: Your Domain**

What do you wish your agent could reach into? A database? A monitoring service? A CMS? Build the MCP server for it.

---

## What You Learned

MCP is your `TOOL_DISPATCH` dictionary, but standardized:
- Tools are discoverable (the client asks the server what it can do)
- Tools are composable (connect multiple servers to one agent)
- Tools are shareable (someone else's server works with your agent)
- Tools are language-agnostic (the server can be Python, TypeScript, Rust, anything)

Docker's MCP catalog has 200+ servers. The ecosystem is real. But now you know how to build your own.

---

→ [Next: Subagents](03-subagents.md)
