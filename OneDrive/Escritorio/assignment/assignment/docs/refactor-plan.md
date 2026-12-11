# Refactor plan: split prettytable.py

Source of the figures: [explore-report.md](explore-report.md). Nothing has been changed yet.

## 1. Result

`src/prettytable/prettytable.py` (about 3,350 lines) becomes 13 files, none over 600 lines
(the largest is about 475). `prettytable.py` stays as a module of about 420 lines: it holds
the `PrettyTable` class definition, `__init__`, the deprecation machinery, and re-exports.
Anyone importing from `prettytable` or `prettytable.prettytable` sees the same names, the
same objects and the same behaviour as today.

## 2. Rules

- No behaviour change. Code moves; it is not rewritten. Output of every table format is
  byte-identical.
- No edit under `tests/`. The 338 existing tests are the proof.
- Every name that `__init__.py`, `colortable.py` and the tests import from
  `prettytable.prettytable` keeps working, private names included (`_str_block_width`,
  `_warn_deprecation`, the `_DEPRECATED_*` constants, `OptionsType`, `TableHandler`, the
  `from_*` functions).
- Every file under 600 lines.
- One commit per move, each green, made only after you have read the diff.

## 3. Files

| File | What it holds | Est. lines |
|---|---|---|
| `_types.py` | License header, type aliases, the three style enums, the deprecated-constant values, the default align key | 160 |
| `_util.py` | The observable dict helper, the size helper, the Unicode width function | 90 |
| `_state.py` | A base class that only declares the table's attributes and their types (no logic) | 110 |
| `_validators.py` | The option and argument validators | 250 |
| `_properties_core.py` | Properties for rows, fields, sorting, titles, headers, borders and rules | 475 |
| `_properties_format.py` | Properties for number formats, padding, drawing characters, attributes | 465 |
| `_styles.py` | Option merging and the preset styles (markdown, double border and so on) | 170 |
| `_data.py` | Adding and removing rows and columns, copy, width computation, row formatting | 385 |
| `_render_text.py` | Plain-text rendering and pagination | 405 |
| `_render_html.py` | HTML rendering | 235 |
| `_render_other.py` | CSV, JSON, LaTeX and MediaWiki rendering | 295 |
| `_factories.py` | The `from_*` constructors and the HTML table parser | 250 |
| `prettytable.py` | `PrettyTable` class composed from the files above, `__init__`, re-exports, deprecation hook | 420 |

## 4. Decisions

**How does a method that reads `self._align` pass mypy strict from a file that never
declares it?** Every mixin inherits from `_state.py`, a base class that declares each
attribute with its type and assigns nothing. mypy then knows `_align` and the rest in
every file. `__init__` stays in `PrettyTable` and does the assigning, as today. The
declarations are moved out of the class head, not duplicated.

**Why mixins and not several classes?** `PrettyTable` is one class with shared state, and
Python cannot spread one class over several files. Mixins keep one object with the same
method resolution, the same properties and the same `ColorTable` subclass.

**How do mixins call each other's methods under mypy?** By inheriting from the mixin that
defines them, not by stubs. Validators sit under both property files, and the renderers sit
on top of the styles and data mixins. Two small helpers move to the mixin that uses them
(the column-argument helper to the core properties, the justify helper to text rendering).

**The 900-line attribute-management section does not fit one file.** It is split in two at
the point where rows, sorting and rules end and formats, padding and characters begin.

**How do the factories avoid an import cycle?** They need `PrettyTable`, and
`prettytable.py` re-exports them. `prettytable.py` imports them at the very bottom, after
the class exists. If that proves fragile, the fallback is a lazy module-level lookup.

**Do the deprecation constants and hook stay put?** Yes, in `prettytable.py`. The hook
reads the module's own globals, and a test imports deprecated names from that exact module.
The constants are defined in `_types.py` and imported into it, so they are in those globals.

**Will ruff complain about names imported only to re-export them?** Yes (unused import). The
re-exports use the explicit `import X as X` form, which ruff accepts and which adds no new
public list.

**Does `_str_block_width` stay the same object?** Yes. It moves with its cache to
`_util.py` and is re-exported, so the tests importing it get the identical function.

## 5. Moves

1. Add `_types.py`: move enums, aliases and deprecated values; re-export from `prettytable.py`.
2. Add `_util.py`: move the three helpers; re-export.
3. Add `_state.py`: move the attribute declarations into a base class; `PrettyTable` inherits it.
4. Add `_validators.py` as a mixin on `_state`; `PrettyTable` inherits it.
5. Add `_properties_core.py` (with the column-argument helper) as a mixin on validators.
6. Add `_properties_format.py` as a mixin on validators.
7. Add `_styles.py` as a mixin.
8. Add `_data.py` as a mixin.
9. Add `_render_text.py` (with the justify helper) as a mixin on styles and data.
10. Add `_render_html.py` as a mixin on styles and data.
11. Add `_render_other.py` (CSV, JSON, LaTeX, MediaWiki) as a mixin on styles and data.
12. Add `_factories.py`; re-export from the bottom of `prettytable.py`. Confirm no file
    is over 600 lines.

## 6. Checks

After every commit, from CLAUDE.md:

```
pytest tests
mypy src
ruff check --no-fix src tests
```
