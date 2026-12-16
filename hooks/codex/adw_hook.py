import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common_hook_core import main


if __name__ == "__main__":
    raise SystemExit(main({"SessionStart": "start", "UserPromptSubmit": "prompt",
                           "PostToolUse": "check", "session_start": "start",
                           "user_prompt_submit": "prompt", "post_tool_use": "check"}))
