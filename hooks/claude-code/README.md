# Claude Code

Register `python3 hooks/claude-code/adw_hook.py` as a command hook for
`SessionStart`, `UserPromptSubmit` and `PostToolUse`. Resolve the script
from the skill root when the client runs in another directory.

Send one JSON object on stdin with `hook_event_name`. Prompt submissions
use `prompt` to choose a writing profile. For edits, pass the changed
document in `tool_input.file_path` and its working directory in `cwd`.
The response supplies `hookSpecificOutput.additionalContext` for the client.
An empty object means there is nothing to add.

The adapter stores no prompts. Set `ADW_OVERLAY` to a private copy of the
[preference ledger](../preference_ledger.template.json) to apply house rules.
