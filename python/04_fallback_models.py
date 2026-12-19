"""Fall back to other models when the one you want can't answer.

Failover between providers of the same model happens on its own. To fall
back to *other* models too, list up to three in `models`, in order. The
answer's `model` names the model that actually answered, and you pay that
model's price.

    python 04_fallback_models.py
"""

import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1"),
)

reply = client.chat.completions.create(
    model="claude-sonnet-5-5",
    messages=[{"role": "user", "content": "Summarise in one line: the printer on level 3 is jammed again."}],
    # `models` isn't an OpenAI field, so the SDK sends it through extra_body.
    extra_body={"models": ["gpt-6-luna", "claude-haiku-5-5"]},
)

print("answered by:", reply.model)
print(reply.choices[0].message.content)
