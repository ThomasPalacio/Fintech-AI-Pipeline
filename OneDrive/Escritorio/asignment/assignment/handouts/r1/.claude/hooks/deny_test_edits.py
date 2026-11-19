"""PreToolUse. Refuse any edit to a test file that git tracks.

Untracked test files are the agent's own: the tests for an issue go in a
new file, and the agent may rewrite that file until it is committed. Once
committed, a test file is part of the suite and read-only. The 338 tests
that came with the clone are tracked from the start, and a suite the agent
can edit proves nothing.
"""

from __future__ import annotations

import re
import subprocess
import sys

from _common import project_dir, read_event, refuse

event = read_event()
tool_name = event.get("tool_name", "")
tool_input = event.get("tool_input", {})
root = project_dir()
tests_dir = root / "tests"


def under_tests(path_str: str):
    path = (root / path_str).resolve() if path_str else None
    return path if path and (path == tests_dir or tests_dir in path.parents) else None


def is_tracked(path) -> bool:
    proc = subprocess.run(
        ["git", "ls-files", "--error-unmatch", str(path)],
        cwd=root, capture_output=True, check=False,
    )
    return proc.returncode == 0


def is_tracked_test(path_str: str) -> bool:
    path = under_tests(path_str)
    return bool(path) and path.is_file() and is_tracked(path)


if tool_name in {"Edit", "Write", "MultiEdit", "NotebookEdit"}:
    target = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
    if is_tracked_test(target):
        refuse(
            f"Refused: {target} is a committed test file and is read-only for this "
            "project. Add new tests in a new file under tests/."
        )
    sys.exit(0)

if tool_name == "Bash":
    command = tool_input.get("command", "")
    # A heuristic, not a fence: a shell write that names a committed test
    # file. Redirects of the form 2>&1 do not count. The directory itself
    # is not guarded: the stop gate and gate 1 catch a deleted suite.
    writes = re.search(
        r"(?<![0-9&])>{1,2}(?!&)|\bsed\s+-i|\brm\b|\bmv\b|\bcp\b|\btee\b|\btruncate\b",
        command,
    )
    if writes:
        for name in re.findall(r"(?<![\w/.-])tests(?:/[\w.\-/]*)?", command):
            path = under_tests(name)
            if path is None:
                continue
            if is_tracked_test(name):
                refuse(
                    f"Refused: this shell command looks like it writes {name}. "
                    "Committed tests are read-only for this project."
                )
    sys.exit(0)

sys.exit(0)
