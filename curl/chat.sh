#!/usr/bin/env bash
# Send a request. "auto" lets DigitSpace pick the model.
# -i shows the headers too: x-digitspace-provider names who answered.
set -euo pipefail
BASE_URL="${DIGITSPACE_BASE_URL:-https://api.digitspace.ai/v1}"

curl -sS -i "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $DIGITSPACE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "auto",
    "messages": [{ "role": "user", "content": "Say hello in three languages." }]
  }'
