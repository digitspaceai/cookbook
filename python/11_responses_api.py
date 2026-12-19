"""Use OpenAI's Responses API with any model, not only OpenAI's.

Routing, fallback models, caching and billing work as for Chat Completions.

    python 11_responses_api.py
"""

import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1"),
)

response = client.responses.create(
    model="auto",
    instructions="Answer in one sentence.",
    input="What is an AI gateway?",
)

print(response.output_text)
