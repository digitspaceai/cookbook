# Coding tools

Point your coding assistant at DigitSpace and it can use any model in the
catalogue, with failover between providers. Every tool below talks to one of
two addresses:

| Format            | Address                          | Used by                                   |
| ----------------- | -------------------------------- | ----------------------------------------- |
| OpenAI-compatible | `https://api.digitspace.ai/v1`   | Aider, Cline, Continue, Cursor, opencode  |
| Anthropic         | `https://api.digitspace.ai`      | Claude Code                               |

Use `auto` as the model to let DigitSpace pick, `auto:economy` for cheap
background work, or a model ID such as `claude-sonnet-5-5`. Run
`../curl/models.sh` for the full list.

Keep your key in an environment variable, never in a file you commit.

## Claude Code

```bash
export ANTHROPIC_BASE_URL=https://api.digitspace.ai
export ANTHROPIC_AUTH_TOKEN="$DIGITSPACE_API_KEY"
export ANTHROPIC_MODEL=auto
export ANTHROPIC_SMALL_FAST_MODEL=auto:economy
claude
```

Or put the same values under `env` in `~/.claude/settings.json`; see
[`claude-code-settings.json`](claude-code-settings.json).

## Aider

```bash
aider --openai-api-base https://api.digitspace.ai/v1 \
      --openai-api-key "$DIGITSPACE_API_KEY" \
      --model openai/auto
```

The `openai/` prefix tells Aider to use the OpenAI format; the part after it
is the DigitSpace model ID, so `openai/claude-sonnet-5-5` works too.

## opencode

Copy [`opencode.json`](opencode.json) into your project or to
`~/.config/opencode/opencode.json`. It reads the key from
`DIGITSPACE_API_KEY`.

## Continue

Add the models in [`continue.yaml`](continue.yaml) to your Continue config.

## Cline

In Cline's settings choose **OpenAI Compatible**, then:

```text
Base URL: https://api.digitspace.ai/v1
API Key:  your DigitSpace key
Model ID: auto
```

## Cursor

1. Open Cursor's settings, then **Models**.
2. Turn on **OpenAI API Key** and paste your DigitSpace key.
3. Turn on **Override OpenAI Base URL** and enter `https://api.digitspace.ai/v1`.
4. Add a model name, such as `auto` or `claude-sonnet-5-5`, and turn it on.

Cursor's own features, such as Tab completion, keep using Cursor's models.
If Cursor's key check fails, add the model and try a chat anyway.

More detail for each tool: https://digitspace.ai/docs
