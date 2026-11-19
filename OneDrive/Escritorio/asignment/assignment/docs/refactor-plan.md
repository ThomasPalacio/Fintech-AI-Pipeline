# Plan: split `prettytable.py` into files under 600 lines

## Result

`prettytable.py` (about 3,350 lines) becomes 13 files: the existing module plus 12 new
private modules, the largest about 480 lines. `prettytable.py` keeps the `PrettyTable` class
(now built from mixin classes that live in the new files), the deprecation shim, and
re-exports of everything else. Anyone importing `prettytable`, `prettytable.prettytable` or
`prettytable.colortable` sees the same names, the same class, the same output and the same
warnings.

## Rules

- No behaviour change. Code moves verbatim; no renames, no rewrites, no "while I'm here".
- No edit under `tests/`. No new test file either: the existing 338 tests are the proof.
- Every name imported from `prettytable.prettytable` keeps working, private names and the
  deprecated style constants included (`_str_block_width`, `OptionsType`, `FRAME`, `ALL`,
  `TableHandler`, `_warn_deprecation`, `_DEPRECATED_*`, the `from_*` functions, the enums).
- Every file under 600 lines, measured after each move, not estimated.

## Files

Sizes are estimates from the explore report plus imports and headers.

| File | Holds | Est. lines |
|---|---|---|
| `prettytable.py` (kept) | The `PrettyTable` class itself: `__init__`, indexing, `str`/`repr`; the deprecation shim; re-exports | ~400 |
| `_common.py` | Enums, type aliases, the options typed dict, the observable dict, the width helpers | ~190 |
| `_base.py` | Declarations of every `self._x` attribute and its type (no values), plus the two small helpers other parts share | ~110 |
| `_validators.py` | Option and value validation | ~250 |
| `_properties_a.py` | First half of the properties and setters (names, alignment, widths, borders, rules) | ~480 |
| `_properties_b.py` | Second half (formats, padding, characters, escaping, sorting, wrapping) | ~465 |
| `_styles.py` | Option merging and the preset styles | ~165 |
| `_data.py` | Adding rows, columns and dividers, clearing, copying, formatted output | ~195 |
| `_helpers.py` | Private helpers for width, formatting, row selection | ~200 |
| `_text.py` | Plain-text rendering and pagination | ~400 |
| `_html.py` | HTML rendering | ~235 |
| `_export.py` | CSV, JSON, LaTeX and MediaWiki output | ~290 |
| `_factories.py` | `from_csv`, `from_json`, `from_html`, `from_mediawiki`, `from_db_cursor`, the HTML parser | ~250 |

## Decisions

**How does a method that reads `self._align` from a file that never assigns it pass strict
mypy?** `_base.py` declares every attribute with a bare annotation (`_align: ObservableDict`
and so on, no value), using the types in the explore report. Every mixin inherits from it, so
mypy sees the attribute everywhere. `__init__` still does the assigning, in `PrettyTable`.
Nothing runs differently; annotations without values create nothing at runtime.

**How do mixins call each other's methods?** They form one inheritance chain, ordered by
dependency: base, validators, properties, styles, data, helpers, text, html, export,
`PrettyTable`. Each section only calls earlier ones, so every call resolves for mypy. If a
split point turns out to have a backward call, I move the split point, not add a stub.

**Why mixins and not plain functions?** Methods must stay methods: `PrettyTable.get_string`,
subclassing (`ColorTable`) and attribute lookup must behave identically. Inheritance
preserves that.

**Where do the two helpers shared by several parts go?** The column-argument helper and the
justify helper move into `_base.py`, since both the properties and the renderers call them.

**What about the circular import with the factories?** The factories need `PrettyTable`, and
`prettytable.py` must re-export the factories. `_factories.py` imports the class at the top;
`prettytable.py` imports the factories at the bottom, after the class exists, with a comment
and a targeted ruff exemption. Nobody imports `_factories` directly.

**Where do the deprecation shim and its constants stay?** In `prettytable.py`. The shim reads
the module's own globals to build the warning, so it only works there.

**Re-exports and ruff?** Re-exported names use the `import x as x` form, so ruff does not
flag them as unused. I do not add `__all__`, which would change star-import behaviour.

**Does `PrettyTable.__module__` change?** No. The class stays in `prettytable.prettytable`,
so repr, pickling and docs links are unchanged.

## Moves

One commit per move, each green, made only when you ask after reading the diff.

1. Create `_common.py`: enums, aliases, options typed dict, observable dict, width helpers.
2. Create `_base.py`: attribute declarations and the two shared helpers; `PrettyTable`
   inherits from it.
3. Move the validators to `_validators.py`.
4. Move the first half of the properties to `_properties_a.py`.
5. Move the second half to `_properties_b.py`.
6. Move option merging and preset styles to `_styles.py`.
7. Move the data-input methods and the two public misc methods to `_data.py`.
8. Move the private helpers to `_helpers.py`.
9. Move plain-text rendering and pagination to `_text.py`.
10. Move HTML rendering to `_html.py`.
11. Move CSV, JSON, LaTeX and MediaWiki output to `_export.py`.
12. Move the factories and the HTML parser to `_factories.py`; re-export from the bottom of
    `prettytable.py`. Confirm every file is under 600 lines.

## Checks

After every commit, from `CLAUDE.md`:

```bash
pytest tests
mypy src
ruff check --no-fix src tests
```
