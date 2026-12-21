# Java -> Python Detailed Reading Notes

Use this file to refresh concepts after each lesson. Detailed file descriptions are maintained in each day's folder `readme.md`.

## Repository Layout
- `day_XX_topic/` - dedicated folder for one learning day.
- `readme.md` - high-level 30-day roadmap.
- `readings.md` - detailed concepts and examples for all days.
- `day_XX_topic/readme.md` - file inventory and purpose for that day.

## Day 01 — Conditions & Loops
- **Conditions:** `:` replaces `{`; indentation replaces `}`; `elif` replaces `else if`; `and`/`or`/`not` replace `&&`/`||`/`!`.
- **Basic `if`:** Check that a value is not `None` and that `.strip()` is not empty before treating it as valid.
- **Range checks:** Chain comparisons for a range check, for example `200 <= status < 300`.
- **Conditional expression:** `value = "Success" if status == 200 else "Error"` is the Python equivalent of a compact ternary expression.
- **Loops:** Only `for` and `while` (no C-style `for (int i=0; ...)` or `do-while`). Use `range()` for counters and `enumerate()` for index + value.
- **Iteration:** Loop directly over collection items with `for item in items`; use `range(len(items))` when an index is needed.
- **Deduplication:** Strip each word, skip empty values, and add it to a list only when it is not already present.
- **Range examples:** `range(10)` covers `0..9`, `range(5, 10)` covers `5..9`, and `range(0, 10, 2)` produces `0, 2, 4, 6, 8`.
- **While-loop guard:** `while items and steps < max_steps` prevents an empty queue or counter limit from causing extra processing.
- **For/while-else:** An `else` attached to a loop runs after the loop completes normally; it runs when the loop had no iterations, or when no `break` interrupted it.
- **Dictionary comprehensions:** `{key: value for item in items if condition}` builds a dictionary from a collection.
- **Word-length mapping:** Strip each word, filter out blank values, and use `len(word)` as the dictionary value.
- **Unique dictionary keys:** Duplicate stripped words automatically share one dictionary key; later matching entries replace the earlier value.
- **Java Watch-outs:** Whitespace-only strings are truthy, `None` represents a missing Java reference, and `len(x)` is a function rather than a method.

### Day 01 Examples
- **Conditions demo:** [`day01_condition_demo.py`](day_01_conditions_loops/day01_condition_demo.py)
  - Validates a token with `is not None` and `token.strip() != ""`.
  - Maps HTTP status codes to success, client error, or another status.
  - Demonstrates a conditional expression.
  - Validates values from a mixed list containing strings, blanks, spaces, and `None`.
  - Uses a loop `else` to report when no tokens exist.
- **Loops demo:** [`day01_loops_demo.py`](day_01_conditions_loops/day01_loops_demo.py)
  - Strips words and collects only unique, non-blank values.
  - Uses indexed `for` loops and `range()` counter examples.
  - Processes a queue by popping items and stops with a maximum-step guard.
- **Word-length demo:** [`day01_count_word_lengths.py`](day_01_conditions_loops/day01_count_word_lengths.py)
  - Maps Java stream operations to a Python dictionary comprehension.
  - Filters blanks with `if word.strip()`.
  - Trims keys with `word.strip()` and calculates values with `len(word.strip())`.
  - Produces `{"api": 3, "java": 4, "python": 6}` for the sample words.

## Day 02 — Dicts & Comprehensions
- *(Add summary before/after Day 2)*