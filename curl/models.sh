#!/usr/bin/env bash
# List every model you can call. No key needed.
set -euo pipefail
BASE_URL="${DIGITSPACE_BASE_URL:-https://api.digitspace.ai/v1}"

curl -sS "$BASE_URL/models"
