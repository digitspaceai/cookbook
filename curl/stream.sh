#!/usr/bin/env bash
# Stream the answer. The stream ends with "data: [DONE]"; if it doesn't,
# the provider broke off mid-answer and you should retry.
set -euo pipefail
BASE_URL="${DIGITSPACE_BASE_URL:-https://api.digitspace.ai/v1}"

curl -sS -N "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $DIGITSPACE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "auto", "stream": true,
        "messages": [{ "role": "user", "content": "Count to five." }] }'
