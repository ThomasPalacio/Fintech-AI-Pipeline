Line numbers come from the actual file at c:\Users\palac\OneDrive\Escritorio\asignment\assignment\src\prettytable\prettytable.py (3350 lines). Nothing was modified. Banner-less ranges 1-189 and 190-549 and 3083-3350 are partly inferred from code structure. Line 138 is a dashed comment, not a section banner.

### 1. Banner sections
| # | Section | First | Last | Methods (def incl. property/setter) |
|---|---|---|---|---|
| 0 | (no banner) module header: imports, TYPE_CHECKING block incl. OptionsType TypedDict (46-99), enums HRuleStyle/VRuleStyle/TableStyle (100-123), _DEPRECATED_* (126-137), aliases (140-145), ObservableDict (148-181), _get_size (184) | 1 | 189 | 2 (ObservableDict.__init__/__setitem__) plus 1 function |
| 1 | (no banner) class PrettyTable head: __init__ 245, _column_specific_args 489, _justify 505, __getattr__ 515, __getitem__ 523, __str__ 538, __repr__ 541, _repr_html_ 544 | 190 (class at 191) | 549 | 8 |
| 2 | ATTRIBUTE VALIDATORS | 551 | 780 | 17 |
| 3 | ATTRIBUTE MANAGEMENT | 782 | 1683 | 108 (incl. properties, setters, 7 _*_callback methods) |
| 4 | OPTION MIXER | 1685 | 1697 | 1 (_get_options) |
| 5 | PRESET STYLE LOGIC | 1699 | 1830 | 10 |
| 6 | DATA INPUT METHODS | 1832 | 1973 | 9 |
| 7 | MISC PUBLIC METHODS | 1975 | 2008 | 2 (copy, get_formatted_string) |
| 8 | MISC PRIVATE METHODS | 2010 | 2194 | 8 |
| 9 | PLAIN TEXT STRING METHODS | 2196 | 2579 | 6 (get_string, _stringify_hrule/_title/_header/_row, paginate) |
| 10 | CSV STRING METHODS | 2581 | 2620 | 1 |
| 11 | JSON STRING METHODS | 2622 | 2661 | 1 |
| 12 | HTML STRING METHODS | 2663 | 2877 | 3 |
| 13 | LATEX STRING METHODS | 2879 | 3004 | 3 |
| 14 | MEDIAWIKI STRING METHODS | 3006 | 3069 | 1 |
| 15 | UNICODE WIDTH FUNCTION (_str_block_width at 3077) | 3071 | 3081 | 0 (1 function) |
| 16 | TABLE FACTORIES (+ deprecation shims 3314-3350): from_csv 3088, from_db_cursor 3123, from_json 3133, _make_table_handler 3145, TableHandler 3225, from_html 3242, from_html_one 3252, from_mediawiki 3267, _warn_deprecation 3314, module __getattr__ 3333 | 3083 | 3350 | 0 methods (module functions, 1 class) |

### 2. self._ attributes and cross-section private calls
"option attrs" = per-option _title,_start,_end,_fields,_header,_border,_hrules,_vrules,_sortby,_*_char family,_padding_width etc.
| Section | self._ attributes read/written | Private methods called that are defined in another section |
|---|---|---|
| 0 | none | none |
| 1 (head) | writes all option attrs plus _field_names,_rows,_dividers,_style,_options,_none_format,_int_format,_float_format,_custom_format,_align,_valign,_max_width,_min_width,_kwargs,_widths; wires callbacks _align_callback,_valign_callback,_max_width_callback,_min_width_callback,_custom_format_callback,_remove_custom_format_callback (all sec 3) | _validate_option (sec 2) |
| 2 | _field_names,_rows; calls own _validate_* | none |
| 3 | option attrs,_field_names,_rows,_dividers,_align,_valign,_max_width,_min_width,_none_format,_int_format,_float_format,_custom_format | _validate_option,_validate_align,_validate_valign,_validate_function,_validate_header_style,_validate_none_format (sec 2); _column_specific_args (sec 1) |
| 4 | _options | _validate_option (sec 2) |
| 5 | _style,_hrules,_vrules,_horizontal_align_char, all junction chars | none (own _set_*_style) |
| 6 | _rows,_dividers,_field_names,_align,_valign,_widths,_kwargs | _validate_align,_validate_valign (sec 2) |
| 7 | none directly | none |
| 8 | _align,_dividers,_field_names,_rows,_widths,_style,_int_format,_float_format,_custom_format,_min_table_width,_max_table_width | none |
| 9 | _align,_valign,_field_names,_title,_header_style,_horizontal_align_char,_style,_widths,__dict__ | _get_options (4); _compute_widths,_format_rows,_get_dividers,_get_padding_widths,_get_rows (8); _justify (1) |
| 10 | _field_names | _get_options (4); _format_rows,_get_rows (8) |
| 11 | _field_names | _get_options (4); _get_rows (8) |
| 12 | _align,_valign,_field_names,_title | _get_options (4); _format_rows,_get_padding_widths,_get_rows (8) |
| 13 | _align,_field_names | _get_options (4); _format_rows,_get_rows (8) |
| 14 | _field_names,_title | _get_options (4); _format_rows,_get_rows (8) |
| 15 | none | none |
| 16 | __class__ only (uses public API) | none; from_html/from_html_one use TableHandler (_make_table_handler is lru_cached) |

### 3. Names imported from prettytable.py by other code
| Importer (file:line) | Names |
|---|---|
| src/prettytable/__init__.py:6-29 | _DEPRECATED_ALL,_DEPRECATED_DEFAULT,_DEPRECATED_DOUBLE_BORDER,_DEPRECATED_FRAME,_DEPRECATED_HEADER,_DEPRECATED_MARKDOWN,_DEPRECATED_MSWORD_FRIENDLY,_DEPRECATED_NONE,_DEPRECATED_ORGMODE,_DEPRECATED_PLAIN_COLUMNS,_DEPRECATED_RANDOM,_DEPRECATED_SINGLE_BORDER,HRuleStyle,PrettyTable,RowType,TableHandler,TableStyle,VRuleStyle,_warn_deprecation,from_csv,from_db_cursor,from_html,from_html_one,from_json,from_mediawiki. Line 3: __lazy_modules__ = {"prettytable._version","prettytable.prettytable"} |
| src/prettytable/colortable.py:3 | PrettyTable (from .prettytable import PrettyTable) |
| src/prettytable/__main__.py:3-4 | nothing directly from prettytable.py; uses package prettytable (PrettyTable, TableStyle) and prettytable.colortable |
| tests/test_style.py:11 | _str_block_width (from prettytable.prettytable import) |
| tests/test_prettytable.py:2113 | OptionsType (from prettytable.prettytable import); served by module __getattr__ at 3333 with deprecation warning |
| tests/test_prettytable.py:2069-2101 | exec(f"from prettytable.prettytable import {name}") for FRAME,ALL,NONE,HEADER,DEFAULT,MSWORD_FRIENDLY,PLAIN_COLUMNS,MARKDOWN,ORGMODE,DOUBLE_BORDER,SINGLE_BORDER,RANDOM (via _warn_deprecation + module __getattr__, must emit DeprecationWarning) |
| other tests (conftest.py:8, test_html.py:5, test_json.py:3, test_latex.py:3, test_mediawiki.py:5, test_rst.py:3, test_sections.py:3, test_sorting.py:5, test_style.py:10, test_prettytable.py:13) | all via package prettytable, not prettytable.prettytable: PrettyTable,HRuleStyle,VRuleStyle,TableStyle,RowType,from_csv,from_db_cursor,from_html,from_html_one,from_json,from_mediawiki, TableHandler (deprecation test) |

### 4. Attributes assigned in PrettyTable.__init__ (lines 245-488)
Line numbers are exact (grep offset). Two lines = kwargs branch, then default branch.
| Line(s) | Attribute | Type held |
|---|---|---|
| 306 | encoding (public) | str (default "UTF-8") |
| 309 | _field_names | list[str] |
| 310 | _rows | list[RowType] (RowType = list[Any]) |
| 311 | _dividers | list[bool] |
| 312 | _style | None, later TableStyle |
| 315 | _options | list[str] of option names |
| 367 | _none_format | ObservableDict (dict[str, str or None]) |
| 370 | _int_format | ObservableDict |
| 373 | _float_format | ObservableDict |
| 376 | _custom_format | ObservableDict (dict[str, Callable[[str, Any], str]]) |
| 379 | _align | ObservableDict (dict[str, AlignType]) |
| 383 | _valign | ObservableDict (dict[str, VAlignType]) |
| 386 | _max_width | ObservableDict |
| 389 | _min_width | ObservableDict |
| 392 | _kwargs | dict (empty) |
| 396 | _widths | list[int] (only when field_names given) |
| 406 | _title | str or None |
| 407 | _start | int |
| 408 | _end | int or None |
| 409 | _fields | Sequence[str or None] or None |
| 412/414 | _header | bool |
| 416/418 | _use_header_width | bool |
| 419 | _header_style | HeaderStyleType ("cap","title","upper","lower" or None) |
| 421/423 | _border | bool |
| 425/427 | _preserve_internal_border | bool |
| 428 | _hrules | HRuleStyle |
| 429 | _vrules | VRuleStyle |
| 431 | _sortby | str or None |
| 433/435 | _reversesort | bool |
| 436 | _sort_key | Callable[[RowType], SupportsRichComparison] |
| 437 | _row_filter | Callable[[RowType], bool] |
| 440/442 | _escape_data | bool |
| 444/446 | _escape_header | bool |
| 450 | _min_table_width | int or None |
| 451 | _max_table_width | int or None |
| 453/455 | _padding_width | int |
| 456 | _left_padding_width | int or None |
| 457 | _right_padding_width | int or None |
| 459 | _vertical_char | str |
| 460 | _horizontal_char | str |
| 461 | _horizontal_align_char | str or None at init |
| 462 | _header_horizontal_char | str or None |
| 463 | _junction_char | str |
| 464-471 | _top_junction_char,_bottom_junction_char,_right_junction_char,_left_junction_char,_top_right_junction_char,_top_left_junction_char,_bottom_right_junction_char,_bottom_left_junction_char | str or None at init |
| 474/476 | _print_empty | bool |
| 478/480 | _oldsortslice | bool |
| 481 | _format | bool |
| 482 | _xhtml | bool |
| 483 | _attributes | dict[str, str] |
| 485/487 | _break_on_hyphens | bool |

### 5. File layout under 600 lines
All files in src/prettytable/. Sizes are estimates (original range plus ~15-40 lines of imports/headers); not measured. Mixin = a class holding one group of methods that PrettyTable inherits.
| New file | Contents (original lines) | Est. lines |
|---|---|---|
| prettytable.py (kept) | imports; class PrettyTable(mixins...) with __init__, _column_specific_args, _justify, dunders (191-549); _DEPRECATED_*/_warn_deprecation/module __getattr__ (3314-3350); re-exports of from_*, TableHandler, _str_block_width, enums, RowType, OptionsType | ~430 |
| _common.py | 1-189 (enums, aliases, OptionsType, ObservableDict, _get_size) plus _str_block_width (3071-3081) | ~215 |
| _validators.py | 551-780 | ~250 |
| _properties_a.py | 782-1236 (to end of vrules setter) | ~480 |
| _properties_b.py | 1238-1683 (int_format to break_on_hyphens) | ~465 |
| _styles.py | 1685-1830 (option mixer + presets) | ~165 |
| _data.py | 1832-2008 (input methods + copy, get_formatted_string) | ~195 |
| _helpers.py | 2010-2194 (misc private) | ~200 |
| _text.py | 2196-2579 | ~400 |
| _html.py | 2663-2877 | ~235 |
| _export.py | csv, json, latex, mediawiki: 2581-2661 and 2879-3069 | ~290 |
| _factories.py | 3083-3312 (from_*, TableHandler) | ~250 |

Constraints that fix where code must stay: `from prettytable.prettytable import X` must still work for _str_block_width, OptionsType, FRAME/ALL/NONE/HEADER and the style constants, so these names are re-exported from prettytable.py. Module __getattr__ and _warn_deprecation must stay in prettytable.py because _warn_deprecation reads module_globals. __init__.py lists _warn_deprecation and the _DEPRECATED_* names in its import from .prettytable and lazy-loads prettytable.prettytable. from_html relies on the lru_cached _make_table_handler (3145).

Verified: all new files are well under 600 lines; the largest is _text.py at about 400, apart from prettytable.py itself.
