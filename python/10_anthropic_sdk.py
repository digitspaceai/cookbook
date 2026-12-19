"""Use the Anthropic SDK with any model in the catalogue.

DigitSpace speaks Anthropic's Messages API too. Note the base URL has no
"/v1": the SDK adds it.

    python 10_anthropic_sdk.py
"""

import os

from anthropic import Anthropic

client = Anthropic(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_GATEWAY_URL", "https://api.digitspace.ai"),
)

message = client.messages.create(
    model="auto",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Say hello in three languages."}],
)

print(message.content[0].text)
