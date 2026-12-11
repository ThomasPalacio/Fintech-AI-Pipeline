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

Almost everything is in one file, `src/prettytable/prettytable.py` (about 3,350 lines). Its
parts, in order (line numbers are from before any split; see `docs/explore-report.md`):

| Part | Lines | Holds |
|---|---|---|
| Module header | 1-189 | imports, enums, deprecated style constants, `ObservableDict` |
| `PrettyTable` head | 190-549 | `__init__` (assigns every `self._x`), dunders, two small helpers |
| ATTRIBUTE VALIDATORS | 551-780 | `_validate_*` |
| ATTRIBUTE MANAGEMENT | 782-1683 | properties, setters, callbacks (108 methods) |
| OPTION MIXER | 1685-1697 | `_get_options` |
| PRESET STYLE LOGIC | 1699-1830 | preset styles |
| DATA INPUT METHODS | 1832-1973 | adding and removing rows and columns |
| MISC PUBLIC / PRIVATE METHODS | 1975-2194 | `copy`, `get_formatted_string`, width and row helpers |
| PLAIN TEXT STRING METHODS | 2196-2579 | `get_string`, pagination |
| CSV, JSON, HTML, LATEX, MEDIAWIKI | 2581-3069 | one section per output format |
| Width function and TABLE FACTORIES | 3071-3350 | `_str_block_width`, `from_*`, `TableHandler`, deprecation shim |

Sections only call private methods defined in earlier sections. The plan to split the file
into pieces under 600 lines is in `docs/refactor-plan.md`; update this section as moves land.
