"""Answer with fresh results from the web.

Each search costs $0.01 from your credits, plus the model's price for the
longer prompt. Nothing is charged when the request fails. The pages used are
listed in `message.annotations` (non-streamed answers).

You can also add ":online" to the model, as in "auto:online".

    python 07_web_search.py
"""

import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DIGITSPACE_API_KEY"],
    base_url=os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1"),
)

raw = client.chat.completions.with_raw_response.create(
    model="auto",
    messages=[{"role": "user", "content": "What changed in the latest Node.js release?"}],
    extra_body={"web_search": {"max_results": 5}},
)
reply = raw.parse()
message = reply.choices[0].message

print(message.content)
print("\nresults used:", raw.headers.get("x-digitspace-web-search-results", "n/a"))
for note in getattr(message, "annotations", None) or []:
    citation = getattr(note, "url_citation", None)
    if citation:
        print("-", citation.title, citation.url)
