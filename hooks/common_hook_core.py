import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path


PROFILES = {
    "academic_empirical": "01_academic_empirical.md",
    "academic_theory": "02_academic_theory_humanities.md",
    "grants_policy": "03_grants_policy_proposals.md",
    "tech_lay": "04_tech_docs_and_lay_guides.md",
    "essays_media": "05_essays_and_public_media.md",
    "narrative": "06_narrative_and_fiction.md",
}
HINTS = {
    "narrative": r"narrative|fiction|novel|\bstory\b|dialogue|小说|叙事|故事|对白",
    "grants_policy": r"grant|policy|proposal|基金|政策|申报|资政",
    "academic_theory": r"theor(?:y|etical)|humanities|哲学|理论|思想史",
    "academic_empirical": r"empirical|regression|abstract|dataset|manuscript|论文|实证|回归|摘要|样本",
    "tech_lay": r"tech(?:nical)?|readme|tutorial|guide|manual|\bapi\b|教程|指南|技术|科普",
    "essays_media": r"essay|media|blog|newsletter|op.ed|随笔|评论|公众号|专栏",
}


def hash_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def detect_genre(text, file_path):
    for source in (text or "", Path(file_path).stem if file_path else ""):
        for genre, pattern in HINTS.items():
            if re.search(pattern, source, re.I):
                return genre
    return "general"


def load_core_context(skill_root, genre, overlay_path=None, max_chars=8000):
    root = Path(skill_root)
    if max_chars <= 0:
        return ""
    parts = [(root / "SKILL.md").read_text(encoding="utf-8")]
    if overlay_path:
        overlay = json.loads(Path(overlay_path).read_text(encoding="utf-8"))
        parts.insert(0, json.dumps({k: overlay[k] for k in (
            "protected_terms", "extra_track_b_rules", "promote_to_track_a", "suppress_track_b"
        ) if k in overlay}, ensure_ascii=False))
    if genre in PROFILES:
        profile = root / "references" / PROFILES[genre]
        if profile.is_file():
            parts.append(profile.read_text(encoding="utf-8"))
    return "\n\n".join(parts)[:max_chars]


def run_post_edit_lint(skill_root, file_path, genre=None, overlay_path=None):
    script = Path(skill_root) / "scripts" / "adw_lint.py"
    file_path = Path(file_path).resolve()
    if genre is None:
        genre = detect_genre(file_path.read_text(encoding="utf-8"), file_path)
    cmd = [sys.executable, str(script), str(file_path), "--genre", genre, "--json"]
    if overlay_path:
        cmd.extend(["--overlay", str(overlay_path)])
    process = subprocess.run(cmd, capture_output=True, encoding="utf-8")
    # 退出码 1 仍携带完整的检查结果。
    if process.returncode not in (0, 1):
        raise ValueError("Lint invocation failed")
    return json.loads(process.stdout)


def dispatch(data, events, root):
    event = data.get("hook_event_name") or data.get("event") or data.get("type")
    action = events.get(event)
    if not action:
        return {}
    tool = data.get("tool_input") or data.get("toolInput") or {}
    path = (tool.get("file_path") or tool.get("path") or data.get("file_path")
            or data.get("filePath") or data.get("path"))
    if path and data.get("cwd"):
        path = Path(data["cwd"]) / path
    overlay = os.environ.get("ADW_OVERLAY")
    genre = data.get("genre")
    if action in ("check", "report"):
        if not path or not Path(path).is_file():
            return {} if event == "PostToolUse" else {"error": "A readable file is required"}
        if event == "PostToolUse" and (
                data.get("tool_name") in {"Read", "Grep", "Glob"} or
                Path(path).suffix.lower() not in {".md", ".mdx", ".txt", ".rst", ".markdown"}):
            return {}
        result = run_post_edit_lint(root, path, genre, overlay)
        if event != "PostToolUse":
            return result
        notes = [f"{h['line']} {h['rule_id']} {h['guidance']}" for h in result["findings"]]
        context = "\n".join(result["overlay_warnings"] + notes)[:8000]
    else:
        prompt = data.get("prompt") or data.get("user_prompt") or data.get("text") or ""
        digest = hash_text(prompt)
        if action == "prompt" and data.get("previous_hash") == digest:
            return {}
        context = load_core_context(root, genre or detect_genre(prompt, path), overlay)
        if event in {"start", "prompt"}:
            return {"context": context, "prompt_hash": digest}
    if not context:
        return {}
    return {"hookSpecificOutput": {"hookEventName": event, "additionalContext": context}}


def main(events):
    root = Path(__file__).resolve().parents[1]
    try:
        data = json.load(sys.stdin)
        answer = dispatch(data, events, root)
    except (ValueError, TypeError, OSError, AttributeError):
        print(json.dumps({"error": "Invalid hook input or unavailable writing context"}))
        return 1
    print(json.dumps(answer, ensure_ascii=False))
    return 0
