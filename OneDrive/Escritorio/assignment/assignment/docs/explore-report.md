All figures come from an AST scan of src/prettytable/prettytable.py (3350 lines). I did not read tests/test_prettytable.py in full, only grepped it. Nothing was written.

## 1. Banner sections

Banner comments are `####` blocks. They sit at 4-space indent inside `class PrettyTable` (lines 191-3068), except the last two, which are at module level. The "methods" column counts `def`s, so a property getter and its setter count as two.

| # | Section | First line | Last line | Methods |
|---|---|---|---|---|
| 0 | (no banner) module head: license, imports, `OptionsType`, enums, `_DEPRECATED_*`, `ObservableDict`, `_get_size` | 1 | 190 | 0 in class (module-level: `ObservableDict` has 2 methods, `_get_size`; enums `HRuleStyle`, `VRuleStyle`, `TableStyle`) |
| 0b | (no banner) class head: attribute annotations, `__init__`, `_column_specific_args`, `_justify`, `__getattr__`, `__getitem__`, `__str__`, `__repr__`, `_repr_html_` | 191 | 550 | 8 (`__init__` is 245-488) |
| 1 | ATTRIBUTE VALIDATORS | 551 | 781 | 17 |
| 2 | ATTRIBUTE MANAGEMENT | 782 | 1684 | 108 |
| 3 | OPTION MIXER | 1685 | 1698 | 1 (`_get_options`) |
| 4 | PRESET STYLE LOGIC | 1699 | 1831 | 10 |
| 5 | DATA INPUT METHODS | 1832 | 1974 | 9 |
| 6 | MISC PUBLIC METHODS | 1975 | 2009 | 2 (`clear`, `copy`) |
| 7 | MISC PRIVATE METHODS | 2010 | 2195 | 8 |
| 8 | PLAIN TEXT STRING METHODS | 2196 | 2580 | 6 |
| 9 | CSV STRING METHODS | 2581 | 2621 | 1 |
| 10 | JSON STRING METHODS | 2622 | 2662 | 1 |
| 11 | HTML STRING METHODS | 2663 | 2878 | 3 |
| 12 | LATEX STRING METHODS | 2879 | 3005 | 3 |
| 13 | MEDIAWIKI STRING METHODS | 3006 | 3070 | 1 |
| 14 | UNICODE WIDTH FUNCTION (module level) | 3071 | 3082 | 0 methods, 1 function (`_str_block_width`, `@lru_cache`, 3076-3081) |
| 15 | TABLE FACTORIES (module level) | 3083 | 3312 | 0 methods; functions `from_csv`, `from_db_cursor`, `from_json`, `_make_table_handler`, `from_html`, `from_html_one`, `from_mediawiki`, plus class `TableHandler` (3225) |
| 16 | (no banner) deprecation: `_warn_deprecation`, module `__getattr__` | 3314 | 3350 | 0 methods, 2 functions |

The method counts add up to 178 inside the class.

## 2. Per-section `self._` attributes and cross-section private calls

W means written, R means read only. Writes are `self._x = ...`, which includes assignments in `__init__` and in the property setters.

| Section | W (self._ attributes written) | R (self._ data attributes read, not written) | Private methods called that are defined in another section |
|---|---|---|---|
| 0b head / `__init__` | Essentially every option attribute (full list in section 4), plus `_options`, `_kwargs`, `_style`, `_widths`, `_dividers`, `_rows`, `_field_names`, `_xhtml`, and the seven `ObservableDict`s | none beyond what it writes | `_validate_option` (1); callbacks `_remove_custom_format_callback`, `_custom_format_callback`, `_align_callback`, `_valign_callback`, `_max_width_callback`, `_min_width_callback` (all in 2) |
| 1 Validators | none | `_field_names`, `_rows` | none (only calls within section 1) |
| 2 Attribute mgmt | `_align`, `_attributes`, `_border`, `_end`, `_escape_data`, `_escape_header`, `_field_names`, `_fields`, `_format`, `_header`, `_header_style`, `_hrules`, `_vrules`, `_oldsortslice`, `_padding_width`, `_left_padding_width`, `_right_padding_width`, `_preserve_internal_border`, `_print_empty`, `_reversesort`, `_row_filter`, `_sort_key`, `_sortby`, `_start`, `_title`, `_use_header_width`, `_xhtml`, `_break_on_hyphens`, `_min_table_width`, `_max_table_width`, `_vertical_char`, `_horizontal_char`, `_horizontal_align_char`, `_header_horizontal_char`, `_junction_char`, and all 8 other `_*_junction_char`s | `_custom_format`, `_dividers`, `_float_format`, `_int_format`, `_max_width`, `_min_width`, `_none_format`, `_rows`, `_valign` | `_validate_option`, `_validate_none_format`, `_validate_align`, `_validate_valign`, `_validate_header_style`, `_validate_function` (1); `_column_specific_args` (0b) |
| 3 Option mixer | none | `_options` | `_validate_option` (1) |
| 4 Preset styles | `_style`, `_hrules`, `_vrules`, `_horizontal_align_char`, `_top_junction_char`, `_bottom_junction_char`, `_left_junction_char`, `_right_junction_char`, `_top_left_junction_char`, `_top_right_junction_char`, `_bottom_left_junction_char`, `_bottom_right_junction_char` | none (calls its own `_set_*_style` methods) | none |
| 5 Data input | `_rows`, `_dividers`, `_field_names`, `_widths` | `_align`, `_valign`, `_kwargs` | `_validate_align`, `_validate_valign` (1) |
| 6 Misc public | none | none | none |
| 7 Misc private | `_widths` | `_align`, `_custom_format`, `_dividers`, `_field_names`, `_float_format`, `_int_format`, `_max_table_width`, `_min_table_width`, `_rows`, `_style` | none |
| 8 Plain text | `_hrule` | `_align`, `_valign`, `_field_names`, `_header_style`, `_horizontal_align_char`, `_style`, `_title`, `_widths` | `_get_options` (3); `_get_rows`, `_get_dividers`, `_format_rows`, `_compute_widths`, `_get_padding_widths` (7); `_justify` (0b) |
| 9 CSV | none | `_field_names` | `_get_options` (3); `_get_rows`, `_format_rows` (7) |
| 10 JSON | none | `_field_names` | `_get_options` (3); `_get_rows` (7) |
| 11 HTML | none | `_align`, `_valign`, `_field_names`, `_title` | `_get_options` (3); `_get_rows`, `_format_rows`, `_get_padding_widths` (7) |
| 12 LaTeX | none | `_align`, `_field_names` | `_get_options` (3); `_get_rows`, `_format_rows` (7) |
| 13 MediaWiki | none | `_field_names`, `_title` | `_get_options` (3); `_get_rows`, `_format_rows` (7) |

Module-level helpers used across sections:

| Helper | Used by |
|---|---|
| `_str_block_width` (14) | sections 1 (line 770), 7, 8, and `_get_size` |
| `_get_size` (0) | sections 7 and 8 |
| `ObservableDict`, `BASE_ALIGN_VALUE` (0) | `__init__` and section 2 |
| `HRuleStyle`, `VRuleStyle`, `TableStyle` (0) | sections 0b, 2, 4, 8 |
| `TableHandler` (15) | uses `PrettyTable` |

## 3. Names imported from this file by code outside it

| Importer | Names | Mechanism |
|---|---|---|
| `src/prettytable/__init__.py` (lines 5-27) | `_DEPRECATED_ALL`, `_DEPRECATED_DEFAULT`, `_DEPRECATED_DOUBLE_BORDER`, `_DEPRECATED_FRAME`, `_DEPRECATED_HEADER`, `_DEPRECATED_MARKDOWN`, `_DEPRECATED_MSWORD_FRIENDLY`, `_DEPRECATED_NONE`, `_DEPRECATED_ORGMODE`, `_DEPRECATED_PLAIN_COLUMNS`, `_DEPRECATED_RANDOM`, `_DEPRECATED_SINGLE_BORDER`, `HRuleStyle`, `PrettyTable`, `RowType`, `TableHandler`, `TableStyle`, `VRuleStyle`, `_warn_deprecation`, `from_csv`, `from_db_cursor`, `from_html`, `from_html_one`, `from_json`, `from_mediawiki` | `from .prettytable import (...)`; `__lazy_modules__` lists `prettytable.prettytable` |
| `src/prettytable/colortable.py` (line 3) | `PrettyTable` | `from .prettytable import PrettyTable` |
| `src/prettytable/__main__.py` (lines 3-4) | nothing from this file directly | imports `PrettyTable`, `TableStyle` from the package `prettytable`, and `ColorTable`, `Theme`, `Themes` from `colortable` |
| `tests/test_style.py:11` | `_str_block_width` | `from prettytable.prettytable import _str_block_width` |
| `tests/test_prettytable.py:2113` | `OptionsType` | `from prettytable.prettytable import OptionsType`, resolved through the module `__getattr__` (3333-3350) and DeprecationWarning |
| `tests/test_prettytable.py:2069`, `2089` | the deprecated constants `FRAME`, `ALL`, `NONE`, `HEADER`, `DEFAULT` and so on | `exec(f"from prettytable.prettytable import {name}")`, resolved through the module `__getattr__` → `_warn_deprecation`, which reads `_DEPRECATED_<name>` from the module's globals |
| `tests/test_prettytable.py:2119` | `TableHandler` | `from prettytable import TableHandler` (package, not this module) |
| all other tests | none from this module | `tests/conftest.py`, `test_html.py`, `test_json.py`, `test_latex.py`, `test_mediawiki.py`, `test_rst.py`, `test_sections.py`, `test_sorting.py`, `test_colortable.py` import only from the package `prettytable` or `prettytable.colortable` |

Two further constraints on any split:
- `ColorTable(PrettyTable)` in colortable.py reads and writes `self._vertical_char`, `self._horizontal_char` and `self._junction_char` (lines 130-144), and uses `self._theme`.
- `__init__.py`'s own `__getattr__` calls `_warn_deprecation(name, module_globals=globals())`, so the `_DEPRECATED_*` names must stay in the package namespace.

## 4. Attributes assigned in `__init__` (lines 245-488)

**Public**

| Attribute | Type |
|---|---|
| `self.encoding` | `str` (default "UTF-8") |

**Data**

| Attribute | Type |
|---|---|
| `_field_names` | `list[str]`, `[]` |
| `_rows` | `list[list[Any]]` (`list[RowType]`), `[]` |
| `_dividers` | `list[bool]`, `[]` |
| `_style` | `TableStyle \| None`, `None` |
| `_options` | `list[str]`, 49 option names (lines 303-353) |
| `_kwargs` | `dict[str, Any]`, option name to the value passed or `None` |
| `_widths` | `list[int]`, `[]`, assigned in `__init__` only when no `field_names` is given (otherwise the `field_names` setter sets it) |

**Format/align dicts** (each an `ObservableDict`, a `dict[str, ...]` subclass with a `.callback`)

| Attribute | Value type | Callback |
|---|---|---|
| `_none_format` | `str \| None` | `_remove_custom_format_callback` |
| `_int_format` | `str \| None` | `_remove_custom_format_callback` |
| `_float_format` | `str \| None` | `_remove_custom_format_callback` |
| `_custom_format` | `Callable[[str, Any], str]` | `_custom_format_callback` |
| `_align` | `str \| None`, seeded with `BASE_ALIGN_VALUE: "c"` | `_align_callback` |
| `_valign` | `str \| None` | `_valign_callback` |
| `_max_width` | `int \| None` | `_max_width_callback` |
| `_min_width` | `int \| None` | `_min_width_callback` |

**Option attributes** (assigned from `kwargs`, with defaults)

| Attribute | Type | Default |
|---|---|---|
| `_title` | `str \| None` | `None` |
| `_start` | `int` | 0 |
| `_end` | `int \| None` | `None` |
| `_fields` | `Sequence[str \| None] \| None` | `None` |
| `_header` | `bool` | True |
| `_use_header_width` | `bool` | True |
| `_header_style` | `HeaderStyleType` | `None` |
| `_border` | `bool` | True |
| `_preserve_internal_border` | `bool` | False |
| `_hrules` | `HRuleStyle` | `FRAME` |
| `_vrules` | `VRuleStyle` | `ALL` |
| `_sortby` | `str \| None` | `None` |
| `_reversesort` | `bool` | False |
| `_sort_key` | `Callable[[RowType], SupportsRichComparison]` | `lambda x: x` |
| `_row_filter` | `Callable[[RowType], bool]` | `lambda x: True` |
| `_escape_data` | `bool` | True |
| `_escape_header` | `bool` | True |
| `_min_table_width` | `int \| None` | `None` |
| `_max_table_width` | `int \| None` | `None` |
| `_padding_width` | `int` | 1 |
| `_left_padding_width` | `int \| None` | `None` |
| `_right_padding_width` | `int \| None` | `None` |
| `_vertical_char` | `str` | "\|" |
| `_horizontal_char` | `str` | "-" |
| `_junction_char` | `str` | "+" |
| `_horizontal_align_char` | `str \| None` | `None` |
| `_header_horizontal_char` | `str \| None` | `None` |
| `_top_junction_char` | `str \| None` | `None` |
| `_bottom_junction_char` | `str \| None` | `None` |
| `_right_junction_char` | `str \| None` | `None` |
| `_left_junction_char` | `str \| None` | `None` |
| `_top_right_junction_char` | `str \| None` | `None` |
| `_top_left_junction_char` | `str \| None` | `None` |
| `_bottom_right_junction_char` | `str \| None` | `None` |
| `_bottom_left_junction_char` | `str \| None` | `None` |
| `_print_empty` | `bool` | True |
| `_oldsortslice` | `bool` | False |
| `_format` | `bool` | False |
| `_xhtml` | `bool` | False |
| `_attributes` | `dict[str, str]` | `{}` |
| `_break_on_hyphens` | `bool` | True |

Declared as class annotations (lines 192-243) but not assigned in `__init__`: `orgmode: bool` and `_hrule: str`. `_hrule` is set later in `get_string` (section 8).

## 5. Layout with every file under 600 lines

The 600-line limit is easy to keep for non-class code. The 903-line ATTRIBUTE MANAGEMENT section has to be split into two mixins. This layout uses mixin classes, and `PrettyTable` is composed from them in `prettytable.py`. The sizes are estimates and include about 20 lines each of `from __future__`, imports and `TYPE_CHECKING` blocks.

| New file | Source lines | Estimated size |
|---|---|---|
| `_types.py`: license, `OptionsType`, `HRuleStyle`, `VRuleStyle`, `TableStyle`, `_DEPRECATED_*`, `BASE_ALIGN_VALUE`, `RowType`, `AlignType`, `VAlignType`, `HeaderStyleType` | 1-146 plus 140-145 | ~160 |
| `_util.py`: `ObservableDict`, `_get_size`, `_str_block_width` | 148-189 and 3071-3082 | ~90 |
| `_validators.py`: `_ValidatorsMixin` | 551-781 | ~250 |
| `_properties_core.py`: `_PropertiesCoreMixin` (rows through `vrules`, including the width and align callbacks) | 782-1237 | ~475 |
| `_properties_format.py`: `_PropertiesFormatMixin` (`int_format` through `break_on_hyphens`, padding, chars, `format`, `attributes`) | 1239-1684 | ~465 |
| `_styles.py`: `_StylesMixin` (`_get_options`, `set_style`, `_set_*_style`) | 1685-1831 | ~170 |
| `_data.py`: `_DataMixin` (data input, `clear`, `copy`, `get_formatted_string`, `_compute_widths`, `_get_rows`, `_format_rows`, etc.) | 1832-2195 | ~385 |
| `_render_text.py`: `_TextRenderMixin` (`get_string`, `_stringify_*`, `paginate`) | 2196-2580 | ~405 |
| `_render_html.py`: `_HtmlRenderMixin` | 2663-2878 | ~235 |
| `_render_other.py`: `_OtherRenderMixin` (CSV, JSON, LaTeX, MediaWiki) | 2581-2662, 2879-3070 | ~295 |
| `_factories.py`: `from_*`, `_make_table_handler`, `TableHandler` | 3083-3312 | ~250 |
| `prettytable.py` (kept, so `prettytable.prettytable` stays importable): class `PrettyTable(mixins...)` with the annotations, `__init__`, `_column_specific_args`, `_justify`, dunders; re-exports of everything in the section 3 table; `_warn_deprecation`; module `__getattr__` | 191-550, 3314-3350 | ~460 |

Total is about 3,200 lines across 12 files.

Risks for any split:
- `prettytable.py` must keep `_str_block_width`, `OptionsType` (through the module `__getattr__`), `_DEPRECATED_*`, `_warn_deprecation`, `TableHandler` and the `from_*` functions importable. `_warn_deprecation` and the module `__getattr__` must read `globals()` of `prettytable.prettytable`, because tests exec `from prettytable.prettytable import FRAME`.
- `_factories.py` imports `PrettyTable` while `prettytable.py` re-exports the factories. The re-export needs a late import at the bottom of `prettytable.py`, or a lazy module `__getattr__`, to avoid a cycle.
- `get_string`-family methods read `self._get_options`, which lives in `_styles.py`.
- `__init__` calls `_validate_option` (validators) and registers callbacks that live in `_properties_core.py`.
