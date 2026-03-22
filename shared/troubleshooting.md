# Troubleshooting

Common issues and how to fix them.

---

## Authentication Issues

**"Authentication error" or 401 (Track 1)**

Your API key isn't set or is invalid.

```bash
# Check if it's set
echo $ANTHROPIC_API_KEY

# Set it
export ANTHROPIC_API_KEY=sk-ant-...
```

Make sure you're using the right key from [console.anthropic.com](https://console.anthropic.com/).

**"Missing authentication" or login errors (Tracks 2 & 3)**

The Claude Agent SDK authenticates through Claude Code. If you're using a Claude subscription:

```bash
# Check auth status
claude doctor

# Re-authenticate
claude
# or inside a session:
/login
```

If `claude doctor` shows auth errors after logging in, try restarting your terminal. Your subscription credentials are stored locally — you shouldn't need to log in again.

The free Claude.ai plan does not include Claude Code access. You need Pro, Max, Teams, or Enterprise.

If you'd rather use an API key instead of your subscription, set `ANTHROPIC_API_KEY` and the SDK will use that.

---

## Rate Limits

**"Rate limit exceeded" or 429**

You're making too many requests. Wait a minute and try again. If you're running agents in a loop, add a small delay between iterations.

On free tier, rate limits are tighter. Consider upgrading for workshop use.

---

## Track 1: Bare Metal

**Agent loops forever**

Your `while True` loop doesn't have a proper exit condition. Make sure you're checking `response.stop_reason == "end_turn"` and breaking.

**Tool call not being detected**

Check that you're including `tools=tools` in your API call and checking for `response.stop_reason == "tool_use"`.

**subprocess.TimeoutExpired**

The code the agent wrote is taking too long or hanging. Increase the `timeout` parameter in `subprocess.run()`, or the agent wrote an infinite loop.

**Agent can't find files it created**

Check your working directory. `subprocess.run()` inherits the parent process's cwd. Make sure the agent is creating files where it expects to find them.

---

## Track 2: The SDK

**"claude: command not found"**

Claude Code CLI isn't installed or isn't in your PATH.

```bash
npm install -g @anthropic-ai/claude-code
# Then restart your terminal
```

**"claude doctor" shows errors**

Follow the specific guidance from `claude doctor`. Common issues: Node.js version too old (need 18+), missing authentication (run `claude` to log in with your subscription, or set `ANTHROPIC_API_KEY`).

**MCP server won't connect**

Make sure your MCP server script runs independently first:
```bash
python3 my_mcp_server.py
# Should start without errors (it will wait for stdin)
# Ctrl+C to exit
```

If it errors, fix the script before connecting it to the SDK.

**Import errors for claude_agent_sdk**

```bash
pip install --upgrade claude-agent-sdk
# or
npm install @anthropic-ai/claude-agent-sdk@latest
```

---

## Track 3: The Frontier

**WebSearch/WebFetch not working**

These tools require the SDK. They're not available in the bare Anthropic client library (Track 1).

**MCP server crashes during agent run**

Check the server's stderr. Run the server standalone to reproduce the error. Most common cause: unhandled exceptions in tool handlers — always wrap tool logic in try/except.

**Agent context window exhausted**

Long-running agents hit the token limit. Solutions:
- Reduce tool output size (truncate large responses)
- Use subagents so intermediate work doesn't accumulate
- Set `max_turns` to limit session length
- Break the task into smaller sessions with filesystem handoff

---

## General

**Agent doing the wrong thing**

This is a harness engineering problem, not a bug. Options:
- Improve the system prompt / CLAUDE.md
- Add a hook that blocks the unwanted behavior
- Add a verification step that catches the error
- Use a more capable model (try claude-sonnet-4-20250514 → claude-opus-4-20250515)

**Agent taking too long**

Agents can loop for many turns. Set `max_turns` to cap iterations. Or add a system prompt instruction: "Complete this task in 10 tool calls or fewer."

**Want to start fresh**

```bash
# Remove all harness state
rm -rf .harness/

# Remove agent-created files
# (be careful — check what's there first)
ls -la
```
