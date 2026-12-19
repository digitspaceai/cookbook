"""Show the answer as it is written.

The last chunk carries `usage` and an empty `choices` list, so check
`choices` before reading from it. If a provider breaks off mid-stream, the
stream ends without a final chunk: retry when that happens.

    python 02_streaming.py
"""

import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1"),
)

stream = client.chat.completions.create(
    model="auto",
    messages=[{"role": "user", "content": "Count to five, one number per line."}],
    stream=True,
)

usage = None
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
    if chunk.usage:
        usage = chunk.usage

print()
if usage is None:
    print("The stream ended early. Retry the request.")
else:
    print("tokens:", usage.total_tokens)
