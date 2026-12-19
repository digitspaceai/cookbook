"""Let the model call your functions, then answer with their results.

A request with tools only goes to providers that support tools, and with
"auto" it gets a standard model or better.

    python 05_tool_calling.py
"""

import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1"),
)


def get_weather(city: str) -> dict:
    """A stand-in for a real weather service."""
    return {"city": city, "forecast": "thunderstorms after 3pm", "temperature_c": 31}


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string"}},
                "required": ["city"],
            },
        },
    }
]

messages = [{"role": "user", "content": "Should I bring an umbrella in Singapore this afternoon?"}]

# 1. The model decides whether to call a tool.
first = client.chat.completions.create(model="auto", messages=messages, tools=TOOLS)
message = first.choices[0].message

if not message.tool_calls:
    print(message.content)
    raise SystemExit

# 2. Run each call it asked for and send the results back.
messages.append(message.model_dump(exclude_none=True))
for call in message.tool_calls:
    args = json.loads(call.function.arguments)
    print(f"calling {call.function.name}({args})")
    result = get_weather(**args)
    messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})

# 3. The model answers using the results.
final = client.chat.completions.create(model="auto", messages=messages, tools=TOOLS)
print(final.choices[0].message.content)
