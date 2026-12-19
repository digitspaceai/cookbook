"""Run many requests at half price with a batch.

For work that can wait (classifying a backlog, evaluations, summaries).
Answers arrive within 24 hours, often much sooner. The model needs a
provider with a batch service: Anthropic or OpenAI.

DigitSpace's batch API takes the requests inline as JSON, so this example
calls it with httpx (installed with the openai package) instead of the
SDK's file-based batches.

    python 08_batches.py            # create a batch and wait for it
    python 08_batches.py <batch_id> # check one you created earlier
"""

import json
import os
import sys
import time

import httpx

BASE_URL = os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1")
http = httpx.Client(
    base_url=BASE_URL,
    headers={"Authorization": f"Bearer {os.environ['DIGITSPACE_API_KEY']}"},
    timeout=60,
)

TICKETS = {
    "ticket-1": "My card was charged twice.",
    "ticket-2": "How do I export my data?",
    "ticket-3": "The parcel arrived with a cracked screen.",
}


def create() -> str:
    body = {
        "model": "claude-haiku-5-5",
        "requests": [
            {
                "custom_id": ticket_id,
                "body": {
                    "messages": [
                        {"role": "system", "content": "Reply with one word: billing, account or delivery."},
                        {"role": "user", "content": text},
                    ],
                    "max_tokens": 5,
                },
            }
            for ticket_id, text in TICKETS.items()
        ],
    }
    batch = http.post("/batches", json=body).raise_for_status().json()
    print("created", batch["id"], batch["status"])
    return batch["id"]


def wait(batch_id: str) -> None:
    while True:
        batch = http.get(f"/batches/{batch_id}").raise_for_status().json()
        print("status:", batch["status"], batch.get("request_counts", ""))
        if batch["status"] in ("completed", "failed", "expired", "cancelled"):
            break
        time.sleep(30)

    if batch["status"] != "completed":
        return
    results = http.get(f"/batches/{batch_id}/results").raise_for_status().text
    for line in results.splitlines():
        row = json.loads(line)
        if row.get("error"):
            print(row["custom_id"], "error:", row["error"])
        else:
            answer = row["response"]["body"]["choices"][0]["message"]["content"]
            print(row["custom_id"], "->", answer.strip())
    print("cost:", batch.get("cost"))


if __name__ == "__main__":
    wait(sys.argv[1] if len(sys.argv) > 1 else create())
