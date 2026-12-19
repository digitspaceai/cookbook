"""Send your first request.

"auto" lets DigitSpace pick a model that can handle the request at the
lowest price for your project's quality level.

    python 01_first_request.py
"""

import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1"),
)

reply = client.chat.completions.create(
    model="auto",
    messages=[{"role": "user", "content": "Say hello in three languages."}],
)

print(reply.choices[0].message.content)
print("\ntokens:", reply.usage.total_tokens if reply.usage else "n/a")
