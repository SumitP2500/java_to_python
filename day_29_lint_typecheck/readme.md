# Day 29 — Lint & Type-Check

## Goal
Use `ruff` (lint + format) and `mypy` (static types) as the Python equivalents of Checkstyle/SpotBugs/google-java-format and the Java compiler's type checking.

## Files

| File | Purpose |
| :--- | :--- |
| `day29_tasks.py` | Prints the command for each task below (nothing to code). |
| `day29_buggy.py` | File with intentional lint, format and type errors. It still runs. Do **not** edit it; fix a copy (`day29_fixed.py`). |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `javac` type errors (always on) | `mypy` (opt-in, run separately) |
| Checkstyle / PMD / SpotBugs | `ruff check` |
| google-java-format / Spotless | `ruff format` |
| `@SuppressWarnings("unused")` | `# noqa: F401` (ruff), `# type: ignore[code]` (mypy) |
| `pom.xml` plugin config | `pyproject.toml` (`[tool.ruff]`, `[tool.mypy]`) |
| `Optional<String>` | `str \| None` (mypy forces the `None` check) |
| `-Werror` / strict compiler flags | `mypy --strict` |

Rules: type hints are **not** checked at runtime — Python happily runs code mypy rejects. Only mypy (or your IDE) reads them. `ruff check --fix` applies safe fixes only; some fixes are "unsafe" and need `--unsafe-fixes`.
**Pitfall:** ruff's *default* rule set changes between versions. Always pass `--select E,F` (pycodestyle errors + pyflakes) so your output matches this readme.
Common codes: `F401` unused import, `F841` unused local variable, `E401` several imports on one line, `E711` comparison to `None` with `==`, `E712` comparison to `True`/`False` with `==`, `E722` bare `except:`.

## Java vs Python Snippets

**Unused import / variable (tasks 2, 3)**
```java
import java.util.List;                 // IDE / Checkstyle: unused import
int unused = a + b;                    // warning: unused local variable
```
```python
import os                              # ruff F401: `os` imported but unused
unused = a + b                         # ruff F841: local variable assigned but never used
```

**Null comparison (task 2)**
```java
if (value == null) { ... }             // fine in Java
```
```python
if value == None:                      # ruff E711 - use identity instead
    ...
if value is None:                      # correct
    ...
```

**Compiler error vs mypy error (tasks 5, 6)**
```java
int count = "three";                   // does not compile: incompatible types
static int add(int a, int b) { return a + b; }
add("1", 2);                           // does not compile
```
```python
count: int = "three"    # mypy: Incompatible types in assignment (expression has type "str", variable has type "int")
def add(a: int, b: int) -> int: ...
add("1", 2)             # mypy: Argument 1 to "add" has incompatible type "str"; expected "int"
```

**Missing return / Optional (task 5)**
```java
static String firstWord(String text) {
    if (!text.isEmpty()) return text.split(" ")[0];
}                                       // compile error: missing return statement
```
```python
def first_word(text: str) -> str:
    if text:
        return text.split()[0]
                                        # mypy: Missing return statement
def first_word_fixed(text: str) -> str | None:
    return text.split()[0] if text else None
```

**Config (task 8)**
```xml
<!-- pom.xml: maven-checkstyle-plugin, spotless-maven-plugin ... -->
```
```toml
# pyproject.toml
[tool.ruff]
line-length = 88

[tool.ruff.lint]
select = ["E", "F"]

[tool.mypy]
strict = true
```

## Tasks

1. **Install** — `pip install ruff mypy`, then check both versions.
   Expected: a line like `ruff 0.x.y` and `mypy x.y.z` (numbers differ on your machine).
2. **Lint** — `ruff check --select E,F --output-format=concise day_29_lint_typecheck/day29_buggy.py`.
   Expected: 7 findings, ending `Found 7 errors.`: `E401` (line 4), `F401` for `os`, `F401` for `sys` (line 4), `F841` `unused` (line 8), `E711` (line 13), `E712` (line 19), `E722` (line 27). `3 fixable with --fix`.
3. **Auto-fix on a copy** — copy the file to `day29_fixed.py`, run `ruff check --select E,F --fix` on the copy.
   Expected: `Found 7 errors (3 fixed, 4 remaining).` Remaining: `F841`, `E711`, `E712`, `E722` (unused imports are gone, import line split/removed).
4. **Format** — `ruff format --diff day29_fixed.py` shows what changes, then `ruff format day29_fixed.py`.
   Expected diff: spaces in `def sloppy( x,y )` and `x+y` fixed, blank line added after the module docstring. After formatting: `1 file reformatted`; running `ruff format --check` again gives `1 file already formatted`.
5. **mypy** — `mypy day_29_lint_typecheck/day29_buggy.py`.
   Expected: 3 errors, ending `Found 3 errors in 1 file (checked 1 source file)`:
   - line 31 `Missing return statement  [return]`
   - line 40 `Incompatible types in assignment (expression has type "str", variable has type "int")  [assignment]`
   - line 44 `Argument 1 to "add" has incompatible type "str"; expected "int"  [arg-type]`
6. **Strict mode** — `mypy --strict day_29_lint_typecheck/day29_buggy.py`.
   Expected: the same 3 errors plus 1 more: line 36 `Function is missing a type annotation  [no-untyped-def]` (the unannotated `sloppy`) → `Found 4 errors`.
7. **Make it clean** — hand-edit `day29_fixed.py` (use `is None` / truthiness, catch `ZeroDivisionError`, return `None` explicitly with `str | None`, annotate `sloppy`, fix `count` and the `add` call) until all three commands pass.
   Expected: `All checks passed!` (ruff check), `1 file already formatted` (format `--check`), `Success: no issues found in 1 source file` (mypy `--strict`).
8. **Earlier days + config** — run `ruff check --select E,F --statistics day_01_conditions_loops day_05_functions_args`, then `ruff check --select E,F --statistics .` and `mypy day_05_functions_args/day05_tasks.py`. Then create a root `pyproject.toml` with the config snippet above and re-run `ruff check .` (no `--select` needed).
   Expected: `--statistics` prints a count per rule code (typically `E501` line-too-long, `E703` useless-semicolon, `F401`) and `Found N errors.` (N depends on your code); mypy on `day05_tasks.py` prints `Success: no issues found in 1 source file`.

## Notes

- Install the tools first: `pip install ruff mypy`.
- Always pass `--select E,F`: ruff's default rule set changes between versions (verified with ruff 0.17.8 and mypy 2.5.0).
- Task 8 counts depend on how your earlier days' files look, so only the shape of the output is given.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_29_lint_typecheck/day29_tasks.py   # prints the commands; run each one yourself
```

## Done When
- Every command above was run and its output matches the Expected lines
- `day29_fixed.py` passes ruff check, ruff format and mypy `--strict`
- Commit message starts with `day29`
