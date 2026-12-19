#!/usr/bin/env bash
# Rank providers near Singapore first. This changes the ranking only; to
# keep requests inside a region, set the project's data region instead.
set -euo pipefail
BASE_URL="${DIGITSPACE_BASE_URL:-https://api.digitspace.ai/v1}"

curl -sS -i "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $DIGITSPACE_API_KEY" \
  -H "X-DigitSpace-Region: singapore" \
  -H "Content-Type: application/json" \
  -d '{ "model": "auto", "messages": [{ "role": "user", "content": "Hi" }] }'
