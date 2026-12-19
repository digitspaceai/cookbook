# Contributing

Fixes and new recipes are welcome.

- Keep each example short and runnable on its own: one file, one idea.
- Read the key from `DIGITSPACE_API_KEY`. Never commit a key, even an
  expired one.
- Use model IDs that appear in `curl/models.sh`, or `auto`.
- Run the checks before opening a pull request:

  ```bash
  python -m py_compile python/*.py
  (cd typescript && npm install && npx tsc --noEmit)
  ```

If an example doesn't match what the API does, open an issue with the
request you sent and the answer you got (with the key removed).
