# Java -> Python Quick Revision Notes

Short, day-wise notes. File details live in each day's `readme.md`.

## Day 01 — Conditions & Loops

**Conditions**
- `:` + indentation replace `{ }`; `elif` = `else if`
- `and` / `or` / `not` = `&&` / `||` / `!`
- Range check: `200 <= status < 300`
- Ternary: `x = "OK" if status == 200 else "Error"`

**Loops**
- Only `for` and `while` (no C-style for, no do-while)
- `range(5)` → 0..4, `range(5, 10)` → 5..9, `range(0, 10, 2)` → 0,2,4,6,8
- `for item in items` — loop directly over values
- `enumerate(items)` — index + value
- Loop `else` runs only if no `break` happened

**Dict comprehension**
- `{k: v for x in items if cond}`
- Duplicate keys → later value wins

**Java watch-outs**
- `None` = Java `null`; check with `is not None`
- `"   "` (spaces only) is truthy → use `.strip()`
- `len(x)` is a function, not a method

**Examples:** `day01_condition_demo.py`, `day01_loops_demo.py`, `day01_count_word_lengths.py`

---

## Day 02 — Dicts & Comprehensions
- *(add after Day 2)*
