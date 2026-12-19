# DigitSpace Cookbook

![One DigitSpace key connects Python, TypeScript, curl, coding tools and MCP agents to GPT, Claude, Gemini, Grok, DeepSeek, Mistral, Qwen, Kimi and more](assets/banner.svg)

Short, working examples for the [DigitSpace](https://digitspace.ai) API: one
key for GPT, Claude, Gemini, Grok, DeepSeek, Mistral, Qwen and many more
models, with automatic failover between providers.

DigitSpace speaks the OpenAI and Anthropic formats, so you keep the SDKs you
already use and change two lines: the key and the base URL.

The walkthrough is on our blog: [One key, many models: the DigitSpace cookbook](https://digitspace.ai/blog/digitspace-cookbook).

```python
from openai import OpenAI

client = OpenAI(api_key="your-digitspace-key", base_url="https://api.digitspace.ai/v1")
reply = client.chat.completions.create(model="auto", messages=[{"role": "user", "content": "Hello"}])
```

## Start

1. Create a key at [digitspace.ai](https://digitspace.ai/signup) (under **API keys**).
2. Put it in your environment:

   ```bash
   export DIGITSPACE_API_KEY="your-key"
   ```

3. Run an example:

   ```bash
   cd python
   pip install -r requirements.txt
   python 01_first_request.py
   ```

No key yet? `python 12_list_models.py` and `curl/models.sh` work without one.

## Examples

| Recipe                                              | Python                                                         | TypeScript                                                        | curl                                     |
| --------------------------------------------------- | -------------------------------------------------------------- | ----------------------------------------------------------------- | ---------------------------------------- |
| First request with `auto`                           | [01_first_request.py](python/01_first_request.py)              | [01-first-request.ts](typescript/src/01-first-request.ts)         | [chat.sh](curl/chat.sh)                  |
| Streaming                                           | [02_streaming.py](python/02_streaming.py)                      | [02-streaming.ts](typescript/src/02-streaming.ts)                 | [stream.sh](curl/stream.sh)              |
| `auto` quality levels, and who answered             | [03_auto_quality.py](python/03_auto_quality.py)                |                                                                   |                                          |
| Fallback to other models                            | [04_fallback_models.py](python/04_fallback_models.py)          | [03-fallback-models.ts](typescript/src/03-fallback-models.ts)     |                                          |
| Tool calling, full loop                             | [05_tool_calling.py](python/05_tool_calling.py)                | [04-tool-calling.ts](typescript/src/04-tool-calling.ts)           |                                          |
| JSON that matches a schema                          | [06_structured_output.py](python/06_structured_output.py)      | [05-structured-output.ts](typescript/src/05-structured-output.ts) |                                          |
| Web search with citations                           | [07_web_search.py](python/07_web_search.py)                    |                                                                   | [web-search.sh](curl/web-search.sh)      |
| Batches at half price                               | [08_batches.py](python/08_batches.py)                          |                                                                   |                                          |
| Presets you change from the dashboard               | [09_presets.py](python/09_presets.py)                          |                                                                   |                                          |
| Anthropic SDK                                       | [10_anthropic_sdk.py](python/10_anthropic_sdk.py)              |                                                                   |                                          |
| OpenAI Responses API                                | [11_responses_api.py](python/11_responses_api.py)              |                                                                   |                                          |
| List models (no key)                                | [12_list_models.py](python/12_list_models.py)                  | [06-list-models.ts](typescript/src/06-list-models.ts)             | [models.sh](curl/models.sh)              |
| Prefer providers near Singapore                     |                                                                |                                                                   | [region.sh](curl/region.sh)              |

Also:

- **[Coding tools](coding-tools/):** Claude Code, Aider, opencode, Continue, Cline and Cursor.
- **[MCP gateway](mcp/):** one MCP address for your agents, with usage and model tools built in.

## Choosing a model

| Send                                                  | What happens                                                           |
| ----------------------------------------------------- | ---------------------------------------------------------------------- |
| `auto`, `auto:economy`, `auto:balanced`, `auto:best`  | DigitSpace picks the model at that quality level, at the lowest price. |
| `claude-sonnet-5-5`                                   | That model, on whichever provider ranks first; failover to the next.   |
| `anthropic/claude-sonnet-5-5`                         | That model, only on that provider.                                     |
| `@preset/support-bot`                                 | A preset saved in the dashboard.                                       |

Prices, context sizes and capabilities for every model: [digitspace.ai/models](https://digitspace.ai/models).

## TypeScript

```bash
cd typescript
npm install
npx tsx src/01-first-request.ts
```

## Settings the examples read

| Variable                 | Default                         |
| ------------------------ | ------------------------------- |
| `DIGITSPACE_API_KEY`     | none: required, except for the model list |
| `DIGITSPACE_BASE_URL`    | `https://api.digitspace.ai/v1`  |
| `DIGITSPACE_GATEWAY_URL` | `https://api.digitspace.ai` (Anthropic SDK) |

## Keep your key safe

Keep the key on your server, in an environment variable. Never put it in a
browser, a mobile app or a commit. If one leaks, open **API keys** in the
dashboard and choose **Roll secret**: the old secret stops working at once.

## Links

- Docs: https://digitspace.ai/docs
- Models and prices: https://digitspace.ai/models
- Pricing: https://digitspace.ai/pricing
- Blog: https://digitspace.ai/blog
- Questions: hello@digitspace.ai or a GitHub issue

## License

[Apache 2.0](LICENSE). Copy the examples into your own code freely.
