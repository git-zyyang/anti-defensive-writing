# Codex

Run `python3 hooks/codex/adw_hook.py` from the skill root for each event.
Pass one JSON object on stdin. The adapter accepts `hook_event_name` or `event`.

| Event | Input | Response |
| --- | --- | --- |
| SessionStart | Optional genre | Core writing guidance |
| UserPromptSubmit | Prompt in `prompt` | Guidance for the detected genre |
| PostToolUse | Edited document in `tool_input.file_path` | Findings by line |

Read `hookSpecificOutput.additionalContext` when present. Pass `cwd` to resolve
relative filenames. Set `ADW_OVERLAY` to a private JSON file for house rules.
The adapter keeps prompt text in memory for the current invocation only.
