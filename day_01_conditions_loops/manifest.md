# Day 01 — Conditions & Loops Manifest

## Goal
Practice Python conditionals and loops while translating Java `if`, `for`, `while`, stream, and collection patterns.

## Files

| File | Purpose | Key Concepts |
| :--- | :--- | :--- |
| `day01_condition_demo.py` | Demonstrates token validation, HTTP status classification, conditional expressions, iteration, and loop `else`. | `if`, `elif`, `else`, `and`, `None`, `.strip()`, ternary-style expression |
| `day01_loops_demo.py` | Demonstrates direct iteration, indexed iteration, ranges, deduplicated words, and guarded queue processing. | `for`, `while`, `range()`, `enumerate()` concept, list operations |
| `day01_count_word_lengths.py` | Builds a word-to-length dictionary after trimming and filtering the input. | Dictionary comprehension, `len()`, filtering, trimming |

## Java-to-Python Mapping

- Java braces and semicolons become Python indentation and colons.
- Java `else if` becomes `elif`.
- Java `&&`, `||`, and `!` become `and`, `or`, and `not`.
- Java enhanced `for (T item : items)` becomes `for item in items`.
- Java indexed loops become `range(len(items))`, or preferably `enumerate(items)` when both index and value are needed.
- Java streams and `Collectors.toMap()` become filtered dictionary comprehensions for this example.
- Java `null` becomes `None`; use `is not None` when checking it.

## Run

```powershell
python day_01_conditions_loops/day01_condition_demo.py
python day_01_conditions_loops/day01_loops_demo.py
python day_01_conditions_loops/day01_count_word_lengths.py
```

## Expected Examples

- Valid and invalid tokens are printed for blank, whitespace-only, and `None` values.
- Status `201` prints success, status `400` prints client error, and an empty token list triggers loop `else`.
- Unique words are collected as `api`, `java`, and `python`.
- Range output demonstrates `0..9`, `5..9`, and a step of `2`.
- The queue reports the number of processed items.
- The word-length result is `{"api": 3, "java": 4, "python": 6}`.

## Follow-Up

- Prefer `enumerate(items)` for loops that need both an index and a value.
- Replace repeated `.strip()` calls with a local variable when producing production-style code.
- Add `break` cases to test loop `else` behavior with and without interruption.
