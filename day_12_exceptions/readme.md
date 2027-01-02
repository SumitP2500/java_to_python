# Day 12 — Exceptions

## Goal
Map Java `try/catch/finally`, checked/unchecked exceptions, and try-with-resources to Python `try/except/else/finally`, custom exceptions, and context managers.

## Files

| File | Purpose |
| :--- | :--- |
| `day12_tasks.py` | Completed exercises for exception handling, custom exception hierarchies, chaining, context managers, and retries. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `try / catch (E e) / finally` | `try / except E as e / finally` |
| `catch (A \| B e)` | `except (A, B) as e:` |
| `throw new X("msg")` | `raise X("msg")` |
| `class MyEx extends Exception` | `class MyEx(Exception): pass` |
| `new X("m", cause)` / `getCause()` | `raise X("m") from e` / `err.__cause__` |
| `e.getMessage()` | `str(e)` |
| try-with-resources (`AutoCloseable`) | `with` + context manager (`__enter__`/`__exit__`) |
| checked exceptions (`throws`) | none — all exceptions are unchecked |
| `NumberFormatException` | `ValueError` |
| `ArithmeticException` (`/ 0`) | `ZeroDivisionError` |
| `NullPointerException` | `AttributeError` / `TypeError` on `None` |

Rules: first matching `except` wins, so put specific classes before general ones; `else` runs only if `try` raised nothing; `finally` always runs; catch `Exception`, never a bare `except:` (it also swallows `KeyboardInterrupt`); a bare `raise` inside `except` re-raises the current exception.
**Style:** Python prefers EAFP ("easier to ask forgiveness") — just try it and catch, instead of checking first.
**Silent-swallow trap:** `except Exception: pass` hides bugs; handle, log, or re-raise.
`ExceptionGroup` / `except*` exist only in Python 3.11+ (not used in the tasks).

## Java vs Python Snippets

**catch / finally (tasks 1, 2, 3)**
```java
static Integer safeInt(String s) {
    try { return Integer.parseInt(s); }
    catch (NumberFormatException e) { return null; }
}
try { /* ... */ }
catch (ArithmeticException e) { /* ... */ }
catch (RuntimeException e)    { /* ... */ }
finally { System.out.println("finally"); }
```
```python
def safe_int(s):
    try:
        return int(s)
    except ValueError:
        return None

try:
    ...
except ZeroDivisionError:
    ...
except TypeError:
    ...
else:                       # no Java equivalent: only when nothing was raised
    print("else")
finally:
    print("finally")
```

**Custom exception (task 4)**
```java
class InsufficientFunds extends RuntimeException {
    InsufficientFunds(String msg) { super(msg); }
}
if (amt > balance) throw new InsufficientFunds("need " + amt + ", have " + balance);
```
```python
class InsufficientFunds(Exception):
    pass

if amt > balance:
    raise InsufficientFunds(f"need {amt}, have {balance}")
```

**Hierarchy with extra data (task 5)**
```java
class AppException extends Exception { ... }
class ValidationException extends AppException {
    final String field;
    ValidationException(String field, String msg) { super(field + ": " + msg); this.field = field; }
}
```
```python
class AppError(Exception): pass

class ValidationError(AppError):
    def __init__(self, field, msg):
        super().__init__(f"{field}: {msg}")
        self.field = field
```

**Chaining (task 6)**
```java
try { Integer.parseInt(t); }
catch (NumberFormatException e) { throw new ConfigException("bad port", e); }
// later: ex.getCause()
```
```python
try:
    int(t)
except ValueError as e:
    raise ConfigError("bad port") from e
# later: err.__cause__
```

**try-with-resources -> with (task 7)**
```java
try (var in = new FileInputStream("a.txt")) {
    // use in
}   // in.close() always called
```
```python
from contextlib import contextmanager

class Tracker:
    def __enter__(self): ...                    # value bound by `as`
    def __exit__(self, exc_type, exc, tb):      # always runs
        return True                             # True = suppress the exception

@contextmanager
def opened():
    # setup
    try:
        yield                                   # the with-body runs here
    finally:
        ...                                     # cleanup

with opened():
    ...
```

**Retry (task 8)**
```java
for (int i = 1; i <= attempts; i++) {
    try { return task.call(); }
    catch (RuntimeException e) { if (i == attempts) throw e; }
}
```
```python
for i in range(1, attempts + 1):
    try:
        return fn()
    except RuntimeError:
        if i == attempts:
            raise                # re-raise the same exception
```

## Tasks

1. **try/except** — `safe_int(s)` returns `int(s)` or `None` on `ValueError`. Print `safe_int("42")` and `safe_int("abc")`.
   Expected: `42 None`.
2. **Multiple except** — `divide(a, b)` returns `a / b`; on `ZeroDivisionError` return `"div by zero"`, on `TypeError` return `"bad types"`. Print `divide(6, 3)`, `divide(1, 0)`, `divide("a", 1)`.
   Expected: `2.0 div by zero bad types`.
3. **else / finally order** — `flow(fail)`: `try` prints `try` and raises `ValueError` when `fail`; `except ValueError` prints `except`; `else` prints `else`; `finally` prints `finally`. Call `flow(True)` then `flow(False)`.
   Expected: `try`, `except`, `finally`, `try`, `else`, `finally` (one per line).
4. **Custom exception** — `InsufficientFunds(Exception)`; `withdraw(balance, amount)` raises it with `f"need {amount}, have {balance}"` if `amount > balance`, else returns the new balance. Print `withdraw(100, 30)`; catch `withdraw(100, 500)` and print the message.
   Expected: `70`, `need 500, have 100`.
5. **Hierarchy** — `AppError(Exception)`; `ValidationError(AppError)` with `field`; `NotFoundError(AppError)`. `validate(user)` raises `ValidationError("email", "missing @")` if `"@"` not in `user["email"]`; `load(id)` raises `NotFoundError(f"user {id}")` unless `id == 1`. `handle(fn)` calls `fn()` and returns `f"validation failed on {e.field}"` for `ValidationError`, `f"app error: {e}"` for other `AppError`s, else `"ok"` (order the `except` clauses correctly). Print `handle(lambda: validate({"email": "x"}))`, `handle(lambda: load(2))`, `handle(lambda: load(1))`.
   Expected: `validation failed on email app error: user 2 ok`.
6. **Chaining** — `ConfigError(Exception)`; `parse_port(text)` returns `int(text)`; on `ValueError` raise `ConfigError("bad port") from e`. Catch `parse_port("abc")`; print `f"{err} | caused by {type(err.__cause__).__name__}"`, then `err.__cause__`.
   Expected: `bad port | caused by ValueError`, `invalid literal for int() with base 10: 'abc'`.
7. **Context managers** — (a) class `Tracker(events)`: `__enter__` appends `"open"`; `__exit__` appends `f"error:{exc_type.__name__}"` if an exception occurred, then `"close"`, and returns `exc_type is ValueError` (suppresses only `ValueError`). Run `with Tracker(ev): ev.append("work")` and print `ev`. Run again (fresh list) with `raise ValueError("boom")` in the body, print `ev` and then `after` (execution continues). (b) `@contextmanager def opened(events)` appends `"open"`, yields inside `try`, appends `"close"` in `finally`; run with body `ev.append("work")` and print `ev`.
   Expected: `['open', 'work', 'close']`, `['open', 'error:ValueError', 'close'] after`, `['open', 'work', 'close']`.
8. **Retry** — `retry(fn, attempts)` calls `fn()` up to `attempts` times, catching `RuntimeError`; returns the first success; re-raises on the last failure. `flaky()` (counts calls in a global/closure) raises `RuntimeError` on calls 1-2 and returns `"ok"` on call 3. Print `retry(flaky, 3)` and the call count. Then `retry(always_fail, 2)` (counts calls, always raises `RuntimeError`): catch it and print `gave up after <calls>`.
   Expected: `ok 3`, `gave up after 2`.

## Notes

- `ExceptionGroup` / `except*` are **3.11+** and only mentioned for reference; no task needs them.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Task Learnings

- `else` runs only after a `try` completes without an exception; `finally` runs either way.
- Catch specific exception subclasses before their shared base class.
- `raise ConfigError("bad port") from e` keeps the original `ValueError` in `__cause__`.
- A context manager's `__exit__` return value controls suppression; `True` suppresses the matching exception.
- A `@contextmanager` generator should put cleanup in `finally` so it runs if the body raises.
- A retry loop must allow all `attempts`; bare `raise` on the last caught failure preserves the current exception and traceback.
- The retry exercise's counters confirm `flaky` succeeds on its third call and `always_fail` is called twice.

## Run

```powershell
python day_12_exceptions/day12_tasks.py
```

## Done When
- All tasks run and print the expected values
- `python day_12_exceptions/day12_tasks.py` completes successfully
- Commit message starts with `day12`
