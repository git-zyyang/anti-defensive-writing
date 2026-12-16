# Antigravity

Invoke `python3 hooks/antigravity/adw_hook.py` from the skill root with
one event per invocation. The adapter reads stdin and writes JSON to stdout.

* `{"event":"start"}` returns the core writing context.
* `{"event":"prompt","prompt":"Revise the short story"}` selects a profile.
  The caller can supply the preceding `prompt_hash` as `previous_hash` to skip a duplicate.
* `{"event":"check","file_path":"draft.md"}` runs the linter.
* `{"event":"report","file_path":"draft.md"}` returns a fresh report for the named file.

Set `ADW_OVERLAY` for private rules. No event saves prompt text or reports to disk.
