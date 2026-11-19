"""Stop. Refuse to end the turn while any check is red.

Three checks: pytest on the committed test files, mypy on src/, ruff check
with --no-fix. The last flag matters: this repository sets fix = true in
pyproject.toml, so a bare ruff check rewrites source files. Pytest runs only
the test files git tracks: a new, uncommitted test file is the agent's own
and may stay red until the code exists; once committed it is part of the
suite and the gate enforces it.

The gate gives up after five refusals in a row so a stuck agent can hand
the problem back instead of looping. The counter resets on green.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

from _common import read_event, refuse, run, tail, tool


def tracked_tests() -> list[str]:
    code, out = run(["git", "ls-files", "--", "tests/*.py"])
    files = [f for f in out.split() if f.endswith(".py")]
    return files or ["tests"]

MAX_REFUSALS = 5

event = read_event()
session = event.get("session_id", "default")
counter = Path(tempfile.gettempdir()) / f"stop-gate-{session}.count"
refusals = int(counter.read_text()) if counter.exists() else 0

checks = {
    "pytest": [tool("pytest"), "-q", "-x", "--tb=short", "-p", "no:cacheprovider", *tracked_tests()],
    "mypy": [tool("mypy"), "src"],
    "ruff": [tool("ruff"), "check", "--no-fix", "--output-format", "concise", "src", "tests"],
}
failures = []
for name, cmd in checks.items():
    code, output = run(cmd)
    if code != 0:
        failures.append(f"[{name}]\n{tail(output, 15)}")

if not failures:
    counter.unlink(missing_ok=True)
    sys.exit(0)

refusals += 1
counter.write_text(str(refusals))
if refusals > MAX_REFUSALS:
    sys.stderr.write(f"stop gate: still red after {MAX_REFUSALS} refusals, handing back.\n")
    sys.exit(0)

refuse(
    f"Not done: {len(failures)} check(s) red (refusal {refusals} of {MAX_REFUSALS}).\n"
    + "\n\n".join(failures)
)
