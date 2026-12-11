# prettytable, sprint fork

Table rendering library. Source in `src/prettytable/`, tests in `tests/`, documentation in
`PRETTYTABLE.md`. The engineer directs: do the task you are asked for, one at a time, nothing
beyond it.

## Commands

Activate `.venv` first, or call `.venv/bin/pytest`, `.venv/bin/mypy`, `.venv/bin/ruff`.
```bash
pytest tests                      # 338 tests, must stay green
mypy src                          # strict config in pyproject.toml
ruff check --no-fix src tests     # --no-fix matters: pyproject sets fix = true
```

Never run a bare `ruff check`: it rewrites source files. `ruff format`, tox, prek,
pre-commit and black are not checks and are not installed. The commands above are the whole check.

## Git

- Work on `main`. Do not create branches unless the engineer asks for one.
- Commit only when the engineer asks, after they have read the diff. One commit per artifact
  and, in a refactor, one per move, every commit green.
- Never push.

## Invariants

- Committed files under `tests/` are read-only. New tests go in a new file under `tests/`,
  which stays editable until it is committed.
- Every name that `src/prettytable/__init__.py`, `colortable.py` and the tests import from
  `prettytable.prettytable` keeps working, private names included.
- `evaluation/`, `handouts/` and `ASSIGNMENT.md` are for the engineer. Do not read them.

## Hooks, in `.claude/settings.json`

- `deny_test_edits` refuses edits to committed tests, and shell commands that write a
  committed test file. A new test file is yours until it is committed.
- `deny_evaluation` refuses `evaluation/`, `handouts/`, `ASSIGNMENT.md` and searches over
  the whole root. Search `src/`, `tests/` or `docs/`.
- `stop_gate` refuses to end the turn while mypy, ruff or the committed tests are red.
  After five refusals it gives up so you can hand the problem back.

## Layout

`src/prettytable/prettytable.py` is one module of 3350 lines, as found in
`docs/explore-report.md`. `class PrettyTable` spans lines 191-3068; its sections are marked by
banner comments (`####`).

| Section | Lines | Methods |
|---|---|---|
| Module head (imports, enums, `_DEPRECATED_*`, `ObservableDict`, `_get_size`) | 1-190 | 0 |
| Class head (annotations, `__init__`, dunders) | 191-550 | 8 |
| ATTRIBUTE VALIDATORS | 551-781 | 17 |
| ATTRIBUTE MANAGEMENT | 782-1684 | 108 |
| OPTION MIXER | 1685-1698 | 1 |
| PRESET STYLE LOGIC | 1699-1831 | 10 |
| DATA INPUT METHODS | 1832-1974 | 9 |
| MISC PUBLIC METHODS | 1975-2009 | 2 |
| MISC PRIVATE METHODS | 2010-2195 | 8 |
| PLAIN TEXT STRING METHODS | 2196-2580 | 6 |
| CSV STRING METHODS | 2581-2621 | 1 |
| JSON STRING METHODS | 2622-2662 | 1 |
| HTML STRING METHODS | 2663-2878 | 3 |
| LATEX STRING METHODS | 2879-3005 | 3 |
| MEDIAWIKI STRING METHODS | 3006-3070 | 1 |
| UNICODE WIDTH FUNCTION (module level) | 3071-3082 | 0 (1 function) |
| TABLE FACTORIES (module level) | 3083-3312 | 0 (functions and `TableHandler`) |
| Deprecation hook (no banner) | 3314-3350 | 0 (2 functions) |

The plan to split it into files under 600 lines is in `docs/refactor-plan.md`.
