"""Choose how good the model behind "auto" must be, and see who answered.

    auto:economy   basic models and above
    auto:balanced  standard models and above
    auto:best      advanced models only
    auto           your project's setting (Balanced unless you changed it)

The answer's `model` field repeats what you sent. The response header
`x-digitspace-provider` names the provider that answered; the dashboard's
Activity page shows the model it chose and why.

    python 03_auto_quality.py
"""

import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1"),
)

question = "In one sentence: why is the sky blue?"

for quality in ["auto:economy", "auto:balanced", "auto:best"]:
    raw = client.chat.completions.with_raw_response.create(
        model=quality,
        messages=[{"role": "user", "content": question}],
    )
    reply = raw.parse()
    print(f"--- {quality} (provider: {raw.headers.get('x-digitspace-provider', 'unknown')})")
    print(reply.choices[0].message.content)
