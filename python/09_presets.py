"""Call a preset: a model, fallbacks, system prompt and settings saved in
the dashboard, so you can change them without a redeploy.

Create one first under Presets in the dashboard, then:

    DIGITSPACE_PRESET=support-bot python 09_presets.py

Fields you set in the request win over the preset's. The preset's system
prompt comes first, then your own.
"""

import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1"),
)

preset = os.environ.get("DIGITSPACE_PRESET", "support-bot")

reply = client.chat.completions.create(
    model=f"@preset/{preset}",
    messages=[{"role": "user", "content": "Where is my order?"}],
)

print("answered by:", reply.model)
print(reply.choices[0].message.content)
