#!/usr/bin/env python3
"""PreToolUse guard for Claude Code (eval-first-ai plugin).

Blocks, with a reason Claude sees:
1. Any edit inside a sealed evidence bundle (a folder named like `bundle-YYYY-MM-DD` that holds a
   MANIFEST.sha256), or to an existing seal or timestamp file (SEAL-YYYY-MM-DD.txt/.tsq/.tsr).
   Sealed evidence is never modified; a new evaluation gets a new dated bundle.
2. Shell commands that change a sealed bundle or seal file (rm, mv, cp, redirects, sed -i, tee, ...).
3. `git add` of anything under a sensitive path, and a forced `git add` (`-f`) of a folder that
   contains one (including `git add -A -f`, `git add -f .` and `git -C dir add`). Sensitive paths
   come from `.claude/eval-first.json` in the project (`sensitive_paths`), so customer data stays
   out of git even when forced.

Exit code 2 blocks the tool call; stderr is the reason. Anything else is allowed. Standard library
only.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import sys
from pathlib import Path

DEFAULT_BUNDLE = r"bundle-\d{4}-\d{2}-\d{2}"
SEAL = re.compile(r"SEAL-\d{4}-\d{2}-\d{2}\.(txt|tsq|tsr)(\.sha256)?$")
MUTATING = re.compile(
    r"(^|[\s;&|(])(rm|mv|cp|rsync|tee|truncate|chmod|touch|ln|shred)\s|sed\s+-i|>\s*\S"
)
FILE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}


def block(reason: str) -> None:
    print(f"Blocked by eval-first-ai guard: {reason}", file=sys.stderr)
    sys.exit(2)


def load_config(project: Path) -> dict:
    try:
        return json.loads((project / ".claude" / "eval-first.json").read_text())
    except (OSError, ValueError):
        return {}


def resolve(raw: str, cwd: Path) -> Path:
    p = Path(os.path.expanduser(raw))
    return (p if p.is_absolute() else cwd / p).resolve()


def sealed_bundle(path: Path, bundle: re.Pattern) -> Path | None:
    for p in (path, *path.parents):
        if bundle.fullmatch(p.name) and (p / "MANIFEST.sha256").is_file():
            return p
    return None


def check_sealed(path: Path, bundle: re.Pattern) -> None:
    found = sealed_bundle(path, bundle)
    if found is not None:
        block(
            f"{found} is a sealed evidence bundle and is never modified. "
            "Write a new dated bundle instead (/eval-first-ai:seal-evidence)."
        )
    if SEAL.search(path.name) and path.exists():
        block(f"{path} is a seal or timestamp file and is never modified.")


def is_under(path: Path, roots: list[Path]) -> Path | None:
    for root in roots:
        if path == root or root in path.parents:
            return root
    return None


def path_args(command: str) -> list[str]:
    try:
        tokens = shlex.split(command, comments=True)
    except ValueError:
        tokens = command.split()
    out = []
    for t in tokens:
        t = t.lstrip(">")  # `>file` redirects
        if t and not t.startswith("-") and t not in {"|", "&&", "||", ";"}:
            out.append(t)
    return out


def git_adds(command: str, cwd: Path) -> list[tuple[Path, list[str], bool]]:
    """Each `git add` in the command: (working folder, path arguments, whether it forces)."""
    adds = []
    for part in re.split(r"&&|\|\||;|\|", command):
        try:
            tokens = shlex.split(part)
        except ValueError:
            tokens = part.split()
        if not tokens or tokens[0] != "git":
            continue
        base, i = cwd, 1
        while i < len(tokens) and tokens[i].startswith("-"):  # git -C dir, -c k=v, --flags
            if tokens[i] in ("-C", "-c") and i + 1 < len(tokens):
                if tokens[i] == "-C":
                    base = resolve(tokens[i + 1], base)
                i += 2
            else:
                i += 1
        if i >= len(tokens) or tokens[i] != "add":
            continue
        paths, force, literal = [], False, False
        for t in tokens[i + 1 :]:
            if literal or not t.startswith("-"):
                paths.append(t)
            elif t == "--":
                literal = True
            elif t == "--force" or (not t.startswith("--") and "f" in t[1:]):
                force = True
        adds.append((base, paths, force))
    return adds


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return
    tool = event.get("tool_name", "")
    data = event.get("tool_input") or {}
    cwd = Path(event.get("cwd") or os.getcwd())
    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or cwd)
    config = load_config(project)
    bundle = re.compile(config.get("sealed_bundle_pattern") or DEFAULT_BUNDLE)
    sensitive = [resolve(p, project) for p in config.get("sensitive_paths", [])]

    if tool in FILE_TOOLS:
        raw = data.get("file_path") or data.get("notebook_path")
        if raw:
            check_sealed(resolve(raw, cwd), bundle)
        return

    if tool != "Bash":
        return
    command = data.get("command") or ""

    if MUTATING.search(command):
        for raw in path_args(command):
            check_sealed(resolve(raw, cwd), bundle)

    for base, paths, force in git_adds(command, cwd):
        for raw in paths or ["."]:
            target = resolve(raw, base)
            root = is_under(target, sensitive)
            if root is None and force:  # `git add -f data` or `git add -A -f` stages ignored data
                root = next((r for r in sensitive if target in r.parents), None)
            if root is not None:
                block(
                    f"`git add {raw}` would stage {root}, a sensitive path listed in "
                    ".claude/eval-first.json. Customer and sensitive data never enter git."
                )

if __name__ == "__main__":
    main()
