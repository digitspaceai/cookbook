#!/usr/bin/env bash
# Answer with fresh web results ($0.01 per search, from credits).
set -euo pipefail
BASE_URL="${DIGITSPACE_BASE_URL:-https://api.digitspace.ai/v1}"

curl -sS "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $DIGITSPACE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "auto:online",
    "messages": [{ "role": "user", "content": "What changed in the latest Node.js release?" }]
  }'
