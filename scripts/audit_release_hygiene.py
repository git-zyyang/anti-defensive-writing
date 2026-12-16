import argparse
import ast
import json
import math
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

if __package__:
    from .adw_lint import INLINE, LINK_TARGET, blank, mask_blocks
else:
    from adw_lint import INLINE, LINK_TARGET, blank, mask_blocks


AUDITOR = "scripts/audit_release_hygiene.py"
FORBIDDEN = re.compile(
    r"/(?:Users|home)/[A-Za-z0-9_.-]+|[a-z]:[\\/]+Users[\\/]+|\.agents/rules/writing-examples"
    r"|Nature_Upgrade_|\u6b63\u6e90|\u5468\u6587|\u9a6c\u62e5\u519b|\u738b\u6b23|\u5510\u7426"
    r"|\x79ang\x7aheng\x79uan", re.I)
RESTRICTED = re.compile(r"\bCC[\s-]+BY-NC\b", re.I)
MARKDOWN = {"SKILL.md", "README.md", "README.zh-CN.md", "ACKNOWLEDGMENTS.md"}
TARGET = re.compile(LINK_TARGET)

# 仅接受技能清单使用的顶层标量字段，复杂的 YAML 结构交由发布者核实。
SCALAR = re.compile(
    r"""^(?P<key>[a-zA-Z_][\w-]*):[ \t]+(?P<value>"""
    r""""(?:[^"\\\n]|\\.)+"|'(?:[^'\n]|'')+'|"""
    r"""[|>][-+]?(?:\n +\S[^\n]*)+|"""
    r"""(?![-?:](?:\s|$)|[!&*#{}[\],|>@\x60'"])(?!.*:\s)\S[^\n]*?)"""
    r"""[ \t]*$""", re.M)


def valid_header(text):
    header = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", text, re.S)
    if not header:
        return False
    body = header[1]
    if re.sub(r"(?m)^[ \t]*#.*$", "", SCALAR.sub("", body)).strip():
        return False
    keys = set()
    for match in SCALAR.finditer(body):
        key, value = match.groups()
        if key in keys or value.lower() in ("null", "~", "true", "false"):
            return False
        if value.startswith('"') and not json.loads(value).strip():
            return False
        if not value.strip("' ").strip():
            return False
        keys.add(key)
    return {"name", "description"} <= keys


def unsafe_hook(text, name):
    if "last-prompt.txt" in text:
        return True
    if not name.endswith(".py"):
        return bool(re.search(r"(?:write(?:_text|_bytes)?\s*\([^)]*prompt_text|prompt_text.*>>?)", text))
    tree = ast.parse(text)
    for call in ast.walk(tree):
        if not isinstance(call, ast.Call):
            continue
        operation = getattr(call.func, "attr", None) or getattr(call.func, "id", None)
        if operation not in ("write", "writelines", "write_text", "write_bytes", "dump", "print"):
            continue
        if operation == "print" and not any(k.arg == "file" for k in call.keywords):
            continue
        for node in ast.walk(call):
            if isinstance(node, ast.Name) and node.id in {"prompt", "prompt_text", "user_prompt"}:
                return True
            if isinstance(node, ast.Constant) and node.value in ("prompt", "prompt_text", "user_prompt"):
                return True
    return False


def scan_file(name, text, problems):
    if name == AUDITOR:
        return
    if FORBIDDEN.search(name):
        problems.append("Sensitive filename")
        return
    disclaimer = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if name.startswith("tests/") and line.rstrip().endswith("# synthetic-leak-fixture"):
            continue
        if FORBIDDEN.search(line):
            problems.append(f"{name}:{lineno} private identifier or local path")
        if name == "ACKNOWLEDGMENTS.md" and line.startswith("#"):
            disclaimer = "clean-room" in line.lower()
        if RESTRICTED.search(line):
            restricted = name in {"LICENSE", "SKILL.md"} or name.startswith("scripts/")
            if name == "ACKNOWLEDGMENTS.md":
                restricted = not (disclaimer and re.search(
                    r"(?:\bzero\b|\bno\b|\bnot\b|never|without|non-copying).*cop(?:y|ied|ies)|non-copying",
                    line, re.I))
            if restricted:
                problems.append(f"{name}:{lineno} restricted license")
    if name.startswith("hooks/") and unsafe_hook(text, name):
        problems.append(f"{name} unsafe prompt storage")


def check_links(root, name, text, problems):
    blocks, _ = mask_blocks(text.splitlines(), keep_links=True)
    visible = INLINE.sub(lambda m: m.group() if m.group().startswith("(") else blank(m), blocks)
    for match in TARGET.finditer(visible):
        target = re.sub(r"""\s+(?:"[^"]*"|'[^']*')\s*$""", "", match.group()[1:-1].strip()).strip("<>")
        url = urlsplit(target)
        if url.scheme or url.netloc or not url.path:
            continue
        path = ((root / name).parent / unquote(url.path)).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            line = blocks.count("\n", 0, match.start()) + 1
            problems.append(f"{name}:{line} broken link {target}" if not FORBIDDEN.search(target)
                            else f"{name}:{line} private link")


def history(root, problems):
    def git(*args):
        return subprocess.run(["git", "-C", str(root), *args], check=True,
                              capture_output=True).stdout.decode("utf-8", errors="replace")

    if Path(git("rev-parse", "--show-toplevel").strip()).resolve() != root:
        raise ValueError("Repository root required")
    commits = git("rev-list", "--all").splitlines()
    seen = set()
    for commit in commits:
        for entry in git("ls-tree", "-rz", commit).split("\0"):
            if not entry:
                continue
            metadata, name = entry.split("\t", 1)
            _, kind, oid = metadata.split()
            if kind != "blob" or (oid, name) in seen or name == AUDITOR:
                continue
            seen.add((oid, name))
            errors = []
            scan_file(name, git("cat-file", "blob", oid), errors)
            problems.extend(f"{commit[:10]} {error}" for error in errors)
    if not commits:
        problems.append("No commits available for history audit")
    return len(commits)


def audit(root, check_history=False):
    root = root.resolve()
    problems = []
    result = dict(files_scanned=0, problems=problems)
    for name in ("LICENSE", "SKILL.md"):
        if not (root / name).is_file():
            problems.append("Missing " + name)
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if set(relative.parts) & {".git", "__pycache__", ".pytest_cache"}:
            continue
        name = relative.as_posix()
        if not path.is_file() or path.suffix in (".pyc", ".pyo") or name == AUDITOR:
            continue
        if not path.resolve().is_relative_to(root):
            problems.append("External symlink")
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
            result["files_scanned"] += 1
            scan_file(name, text, problems)
            if name == "LICENSE" and "MIT License" not in text:
                problems.append("Missing MIT License declaration")
            if name == "SKILL.md":
                words = len(text.split())
                han = len(re.findall(r"[\u3400-\u9fff]", text))
                tokens = max(math.ceil(words * 4/3), math.ceil((len(text)-han)/6)) + han
                result["skill"] = dict(chars=len(text), words=words, est_tokens=tokens)
                if tokens > 1100:
                    problems.append("SKILL.md exceeds 1100 estimated tokens")
                if not valid_header(text):
                    problems.append("SKILL.md invalid or missing name and description")
            if name in MARKDOWN or (relative.parent == Path("references") and path.suffix == ".md"):
                check_links(root, name, text, problems)
        except (ValueError, SyntaxError, OSError):
            problems.append(f"Could not validate {name}")
    if not result["files_scanned"]:
        problems.append("No files scanned")
    if check_history:
        try:
            result["commits_scanned"] = history(root, problems)
        except (OSError, subprocess.CalledProcessError, ValueError, SyntaxError):
            problems.append("Git history audit failed")
    result["ok"] = not problems
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("repo_root", type=Path)
    parser.add_argument("--check-git-history", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = audit(args.repo_root, args.check_git_history)
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        print("Files scanned", result["files_scanned"])
        print("SKILL.md", result.get("skill", "unavailable"))
        for problem in result["problems"]:
            print(problem)
    return int(not result["ok"])


if __name__ == "__main__":
    raise SystemExit(main())
