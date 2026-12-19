"""Get JSON that matches a schema.

With `json_schema`, routing only uses offers that support structured output.
If a non-streamed answer comes back as broken JSON (a code fence, a trailing
comma), DigitSpace repairs it and adds the header `x-digitspace-repaired: json`.
The repair makes it valid JSON; it doesn't check it against your schema, so
validate what you get.

    python 06_structured_output.py
"""

import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1"),
)

SCHEMA = {
    "type": "object",
    "properties": {
        "category": {"type": "string", "enum": ["billing", "delivery", "product", "other"]},
        "urgent": {"type": "boolean"},
        "summary": {"type": "string"},
    },
    "required": ["category", "urgent", "summary"],
    "additionalProperties": False,
}

ticket = "I was charged twice for order 4417 and need the second charge refunded before payday."

raw = client.chat.completions.with_raw_response.create(
    model="auto",
    messages=[
        {"role": "system", "content": "Classify the customer's ticket."},
        {"role": "user", "content": ticket},
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {"name": "ticket", "strict": True, "schema": SCHEMA},
    },
)
reply = raw.parse()

data = json.loads(reply.choices[0].message.content)
missing = [key for key in SCHEMA["required"] if key not in data]
if missing:
    raise SystemExit(f"Answer is missing {missing}: {data}")

print(json.dumps(data, indent=2))
if raw.headers.get("x-digitspace-repaired") == "json":
    print("(the JSON was repaired by DigitSpace)")
