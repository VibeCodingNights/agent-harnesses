# Setup

Everything you need before the first exercise.

---

## Authentication

There are two ways to authenticate, depending on which track you're working in.

### Option A: Claude Subscription (Tracks 2 & 3)

If you have a Claude Pro, Max, Teams, or Enterprise subscription, you can authenticate directly through your subscription. No API key needed.

```bash
# Install Claude Code CLI first (see Track 2 setup below)
npm install -g @anthropic-ai/claude-code

# Log in with your subscription
claude

# Follow the browser prompt to authenticate
# Your credentials are stored — you won't need to log in again
```

This uses OAuth to authenticate against your existing Claude subscription. The Claude Agent SDK picks up this authentication automatically.

To switch accounts later:
```bash
# Inside a Claude Code session
/login
```

> **Note:** The free Claude.ai plan does not include Claude Code access. You need a paid subscription (Pro, Max, Teams, or Enterprise).

### Option B: API Key (Track 1, or if you prefer)

Track 1 uses the raw `anthropic` Python library, which requires an API key. Get one at [console.anthropic.com](https://console.anthropic.com/).

```bash
export ANTHROPIC_API_KEY=your-key-here
```

Add it to your shell profile (`.bashrc`, `.zshrc`) so it persists.

API keys also work for Tracks 2 & 3 — the SDK will use `ANTHROPIC_API_KEY` if set. But if you already have a Claude subscription, Option A is simpler.

### Cloud providers

If you're using Claude through a cloud provider:

```bash
# Amazon Bedrock
export CLAUDE_CODE_USE_BEDROCK=1
# + configure AWS credentials (aws configure)

# Google Vertex AI
export CLAUDE_CODE_USE_VERTEX=1
# + configure gcloud credentials

# Microsoft Azure AI Foundry
export CLAUDE_CODE_USE_FOUNDRY=1
# + configure Azure credentials
```

---

## Track 1: Bare Metal

Minimal dependencies. You're building from scratch.

```bash
# Python 3.10+
python3 --version

# Install the Anthropic client library
pip install anthropic

# For HTTP tools (exercise 02)
pip install requests
```

That's it. No frameworks.

---

## Track 2: The SDK

The Claude Agent SDK runs on top of Claude Code.

```bash
# Install Claude Code CLI
npm install -g @anthropic-ai/claude-code

# Authenticate (if you haven't already)
# With a subscription: run `claude` and follow the browser login
# With an API key: export ANTHROPIC_API_KEY=your-key

# Verify it works
claude --version
claude doctor

# Install the Python SDK
pip install claude-agent-sdk

# OR the TypeScript SDK
npm install @anthropic-ai/claude-agent-sdk
```

For the MCP exercise:
```bash
# Python MCP SDK
pip install mcp

# OR TypeScript MCP SDK
npm install @modelcontextprotocol/sdk
```

---

## Track 3: The Frontier

Same as Track 2, plus whatever your domain needs.

Research agent:
```bash
# No extra deps — uses built-in WebSearch/WebFetch tools
```

Ops agent:
```bash
pip install mcp  # for the mock MCP server
```

Bring your own:
```bash
# Whatever your domain requires
# MCP server deps, API clients, etc.
```

---

## Editor Setup

Any editor works. If you're using Claude Code as your editor, it's worth noting the recursion: you're using a harness to build a harness. That's fine. In fact, try asking Claude Code to help you build the exercises — it understands the concepts because it *is* one.

---

## Verify Everything Works

### Track 1 (API key)

```python
# test_setup.py
import anthropic

client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=100,
    messages=[{"role": "user", "content": "Say 'harness ready' and nothing else."}],
)
print(response.content[0].text)
```

If it prints "harness ready" (or close), you're good.

### Tracks 2 & 3 (SDK)

```bash
# Verify Claude Code is authenticated
claude doctor

# Quick smoke test
claude -p "Say 'harness ready' and nothing else."
```

If `claude doctor` shows no auth errors and the smoke test responds, you're set. No API key needed if you authenticated with your subscription.
