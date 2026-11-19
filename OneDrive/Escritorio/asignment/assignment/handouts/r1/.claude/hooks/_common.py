"""Shared helpers for the hooks. Standard library only."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def read_event() -> dict:
    """The hook input is one JSON object on stdin."""
    try:
        return json.load(sys.stdin)
    except json.JSONDecodeError:
        return {}


def project_dir() -> Path:
    return Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()).resolve()


def tool(name: str) -> str:
    """Prefer the project's virtualenv, then whatever is on PATH."""
    venv = project_dir() / ".venv" / "bin" / name
    if venv.exists():
        return str(venv)
    return shutil.which(name) or name


def run(cmd: list[str]) -> tuple[int, str]:
    """Run a check from the project root. Returns exit code and merged output."""
    proc = subprocess.run(
        cmd, cwd=project_dir(), capture_output=True, text=True, check=False
    )
    return proc.returncode, (proc.stdout + proc.stderr)


def tail(text: str, lines: int = 25) -> str:
    return "\n".join(text.rstrip().splitlines()[-lines:])


def refuse(message: str) -> None:
    """Exit code 2 is the one code the harness treats as a refusal.

    Everything on stderr is handed to the agent as the reason.
    """
    sys.stderr.write(message.rstrip() + "\n")
    sys.exit(2)
