# MCP gateway

`https://api.digitspace.ai/mcp` is one MCP server (streamable HTTP) that
your agents connect to with a DigitSpace API key. It gives them:

- **DigitSpace's own tools**, with no setup: `get_account`, `get_usage`,
  `get_usage_breakdown`, `list_models`, `list_image_models`, `chat` and
  `generate_image`. `chat` and `generate_image` are charged like normal
  requests; the others are free.
- **Your organisation's MCP servers.** Add them once under
  **Organization → MCP servers** in the dashboard, and every agent sees
  their tools as `<server>__<tool>`, such as `github__create_issue`.

## Claude Code

```bash
claude mcp add --transport http digitspace https://api.digitspace.ai/mcp \
  --header "Authorization: Bearer $DIGITSPACE_API_KEY"
```

## Cursor and other `mcpServers` clients

Add the entry in [`mcp.json`](mcp.json) to your client's MCP settings
(for Cursor, `.cursor/mcp.json` or `~/.cursor/mcp.json`). Replace the placeholder with your key,
and keep that file out of version control.

## Try it

Once connected, ask your agent:

- "How much did my project spend on AI in the last 7 days, by model?"
- "Which models under $1 per million input tokens support tools?"

More: https://digitspace.ai/docs/tools/mcp-gateway
