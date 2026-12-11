"""PreToolUse. Keep the agent out of evaluation/, handouts/ and ASSIGNMENT.md.

The evaluation folder in the repository root holds the acceptance tests and
the gates. They are for the engineer, who runs them from a terminal. An agent
that reads them writes to the answer sheet instead of to the spec. The
assignment next to it is the engineer's brief, not the agent's: the agent
works from what the engineer asks for, one task at a time. The handouts are
the engineer's too: the engineer installs them and pastes the briefs.

All three live inside the root, so a search over the whole root reaches them: a
Grep or Glob without a narrower path, or a recursive grep from the shell, is
refused too. Search src/, tests/ or docs/ instead.
"""

from __future__ import annotations

import glob
import re
import shlex
import sys
from pathlib import Path

from _common import project_dir, read_event, refuse

MESSAGE = "Refused: evaluation/, handouts/ and ASSIGNMENT.md are for the engineer, not the agent."
SEARCH_MESSAGE = (
    "Refused: a search over the whole root reaches evaluation/, handouts/ and ASSIGNMENT.md. "
    "Search a folder instead: src/, tests/ or docs/."
)
SEARCHERS = {"grep", "rg", "ag", "ack", "egrep", "fgrep"}
NAME = re.compile(r"(^|[\s\"'=:/])(evaluation(/|\b)|handouts(/|\b)|assignment\.md\b)", re.IGNORECASE)
GUARDED = ("evaluation", "handouts", "assignment.md")
GLOB_TRIGGER = re.compile(r"[/*?\[]|\.\.")

event = read_event()
tool_name = event.get("tool_name", "")
tool_input = event.get("tool_input", {})
root = project_dir()


def has_evaluation_part(path_str: str) -> bool:
    """Case-insensitive: true if a literal or resolved part of path_str is
    "evaluation", "handouts" or "ASSIGNMENT.md".

    A path that cannot be resolved (for example an embedded null byte)
    is treated as naming evaluation/: fail closed, not open.
    """
    if not path_str:
        return False
    path = Path(path_str)
    try:
        resolved = (path if path.is_absolute() else root / path).resolve()
    except (ValueError, OSError):
        return True
    parts = list(path.parts) + list(resolved.parts)
    return any(part.lower() in GUARDED for part in parts)


def word_names_evaluation(word: str) -> bool:
    """A Bash word names evaluation/ directly, by case, or through a shell
    glob (for example eval*) that a real directory expands into.

    A word the filesystem cannot expand is treated as naming evaluation/:
    fail closed, not open.
    """
    if has_evaluation_part(word):
        return True
    if not GLOB_TRIGGER.search(word):
        return False
    pattern = word if Path(word).is_absolute() else str(root / word)
    try:
        matches = glob.glob(pattern, recursive=True)
    except (ValueError, OSError):
        return True
    return any(has_evaluation_part(match) for match in matches)


def searches_root(word: str) -> bool:
    """A search target that is the root itself or one of its parents."""
    try:
        target = (Path(word) if Path(word).is_absolute() else root / word).resolve()
    except (ValueError, OSError):
        return True
    return target == root or target in root.parents


def pytest_start(words: list) -> int | None:
    """Index of the first positional argument after the pytest invocation.

    Matches a direct call (pytest, .venv/bin/pytest) or one via -m
    (python -m pytest, python3 -m pytest, .venv/bin/python -m pytest; the
    -m form already puts a literal "pytest" word in the list).

    A flag that takes a separate value, for example --confcutdir DIR, may
    be misread here as a positional path; accepted.
    """
    for i, word in enumerate(words):
        if word == "pytest" or word.endswith("/pytest"):
            return i + 1
    return None


try:
    if tool_name == "Bash":
        command = tool_input.get("command", "")
        if NAME.search(command):
            refuse(MESSAGE)
        for segment in re.split(r"&&|\|\||;|\|", command):
            try:
                words = shlex.split(segment)
            except ValueError:
                words = segment.split()
            for word in words:
                if not word.startswith("-") and word_names_evaluation(word):
                    refuse(MESSAGE)
            if words and Path(words[0]).name in SEARCHERS:
                flags = " ".join(w for w in words[1:] if w.startswith("-"))
                recursive = Path(words[0]).name != "grep" or re.search(r"^-[a-zA-Z]*[rR]|--recursive|--dereference-recursive", flags, re.M)
                targets = [w for w in words[1:] if not w.startswith("-")][1:]
                if recursive and (not targets or any(searches_root(t) for t in targets)):
                    refuse(SEARCH_MESSAGE)
            start = pytest_start(words)
            if start is None:
                continue
            for word in words[start:]:
                if word.startswith("-"):
                    continue
                target = (
                    Path(word).resolve() if Path(word).is_absolute() else (root / word).resolve()
                )
                if root != target and root not in target.parents:
                    refuse(MESSAGE)
        sys.exit(0)

    if tool_name in {"Read", "Edit", "Write", "MultiEdit", "NotebookEdit"}:
        if has_evaluation_part(tool_input.get("file_path") or tool_input.get("notebook_path") or ""):
            refuse(MESSAGE)
        sys.exit(0)

    if tool_name in {"Grep", "Glob"}:
        path_str = tool_input.get("path", "")
        pattern = tool_input.get("pattern", "")
        search_root = root
        if path_str:
            search_root = (
                Path(path_str).resolve()
                if Path(path_str).is_absolute()
                else (root / path_str).resolve()
            )
        if search_root == root or search_root in root.parents:
            refuse(SEARCH_MESSAGE)
        if (
            any(part.lower() in GUARDED for part in search_root.parts)
            or ".." in pattern
            or "evaluation" in pattern.lower()
            or "handouts" in pattern.lower()
            or "assignment" in pattern.lower()
        ):
            refuse(MESSAGE)
        sys.exit(0)

    sys.exit(0)
except SystemExit:
    raise
except Exception:
    refuse("Refused: evaluation guard could not check this call.")
