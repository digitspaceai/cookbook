"""List every model you can call. No key needed.

The list has IDs and the providers that serve each one. Prices, context
sizes and capabilities are on https://digitspace.ai/models.

    python 12_list_models.py
    python 12_list_models.py claude   # only IDs containing "claude"
"""

import os
import sys

import httpx

BASE_URL = os.environ.get("DIGITSPACE_BASE_URL", "https://api.digitspace.ai/v1")
needle = sys.argv[1].lower() if len(sys.argv) > 1 else ""

models = httpx.get(f"{BASE_URL}/models", timeout=30).raise_for_status().json()["data"]
shown = [m for m in models if needle in m["id"].lower()]

for model in sorted(shown, key=lambda m: m["id"]):
    print(f"{model['id']:<36} {', '.join(model.get('providers', []))}")
print(f"\n{len(shown)} of {len(models)} models")
