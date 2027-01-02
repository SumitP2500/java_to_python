# Day 13 — Context Managers

## Goal
Replace Java's try-with-resources and try/finally cleanup with `with`, `__enter__`/`__exit__`, and `@contextmanager`.

## Files

| File | Purpose |
| :--- | :--- |
| `day13_tasks.py` | Completed exercises for `with`, class-based and generator context managers, cleanup order, and stdout capture. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `try (var r = open())` | `with open(...) as f:` |
| `AutoCloseable.close()` | `__exit__(self, exc_type, exc, tb)` |
| resource setup in constructor | `__enter__` (its return value binds to `as x`) |
| `try { } finally { cleanup(); }` | `@contextmanager` generator with `try: yield ... finally:` |
| `catch (X e) { /* ignore */ }` | `with contextlib.suppress(X):` |
| several resources in one `try (...)` | `with a(), b():` or `ExitStack` |

Rules: `__exit__` runs on success AND on exception; returning `True` from `__exit__` swallows the exception, `False`/`None` re-raises it; multiple `with` items close in reverse (LIFO) order, same as Java.
**Pitfall:** in `@contextmanager`, cleanup must sit in `try/finally` around `yield`, otherwise an exception in the body skips it.

## Java vs Python Snippets

**try-with-resources -> `with` (task 1)**
```java
try (var reader = new BufferedReader(new FileReader("a.txt"))) {
    System.out.println(reader.readLine());
}   // reader.close() called automatically
```
```python
with open("a.txt") as f:
    print(f.readline())
# f.closed is True here
```

**AutoCloseable -> `__enter__`/`__exit__` (tasks 2, 6)**
```java
class Tag implements AutoCloseable {
    Tag() { System.out.println("enter"); }
    @Override public void close() { System.out.println("exit"); }
}
try (Tag t = new Tag()) { System.out.println("inside"); }
```
```python
class Tag:
    def __enter__(self):
        print("enter")
        return self
    def __exit__(self, exc_type, exc, tb):
        print("exit")
        return False          # do not swallow exceptions

with Tag():
    print("inside")
```

**try/finally -> `@contextmanager` (tasks 3, 7, 8)**
```java
System.out.println("== X ==");
try { System.out.println("body"); }
finally { System.out.println("== end =="); }
```
```python
from contextlib import contextmanager

@contextmanager
def banner(title):
    print(f"== {title} ==")
    try:
        yield                  # the with-body runs here
    finally:
        print("== end ==")
```

**Ignore an exception (task 4)**
```java
try { int x = 1 / 0; } catch (ArithmeticException ignored) { }
```
```python
from contextlib import suppress

with suppress(ZeroDivisionError):
    1 / 0
```

**Exception-aware exit: commit / rollback (task 6)**
```java
try {
    db.begin();
    db.insert("row");
    db.commit();
} catch (RuntimeException e) {
    db.rollback();
    throw e;
}
```
```python
def __exit__(self, exc_type, exc, tb):
    print("COMMIT" if exc_type is None else "ROLLBACK")
    return False               # re-raise the original exception
```

## Tasks

1. **`with open`** — Write `"hello\nworld\n"` to `day13_tmp.txt`, read it back inside a `with`, print the lines without newlines, show that `f.closed` is `False` inside the block and `True` after it, then delete the file.
   Expected: `['hello', 'world']`, `False` inside, `True` after.
2. **Class-based manager** — `class Tag` with `__enter__` printing `enter` and `__exit__` printing `exit`. Run `with Tag(): print("inside")`.
   Expected: `enter`, `inside`, `exit`.
3. **`@contextmanager`** — `banner(title)` prints `== title ==` before and `== end ==` after the body. Use `with banner("X"): print("body")`.
   Expected: `== X ==`, `body`, `== end ==`.
4. **`suppress`** — Inside `with suppress(ZeroDivisionError):` print `before`, evaluate `1 / 0`, then print `skipped`. After the block print `done`.
   Expected: `before`, `done` (`skipped` never prints).
5. **Timer** — `class Timer` stores `self.elapsed` (seconds, via `time.perf_counter`) in `__exit__`. Use it around `time.sleep(0.12)` and print `elapsed >= 0.1: ` plus the boolean.
   Expected: `elapsed >= 0.1: True`.
6. **Transaction** — `class Transaction`: `__enter__` prints `BEGIN`; `__exit__` prints `COMMIT` when no exception, else `ROLLBACK`, and returns `False`. Run one good block (`print("insert row")`) and one failing block (`print("insert bad")` then `raise ValueError("boom")`) wrapped in `try/except ValueError`.
   Expected: `BEGIN`, `insert row`, `COMMIT`, `BEGIN`, `insert bad`, `ROLLBACK`, `caught: boom`.
7. **Cleanup order** — `res(name)` is a `@contextmanager` printing `open name`, yielding, then `close name` in a `finally`. (a) `with res("A"), res("B"): print("work")`. (b) the same with `ExitStack` and `enter_context` for names `X`, `Y`, `Z` in a loop.
   Expected: `open A`, `open B`, `work`, `close B`, `close A`, then `open X`, `open Y`, `open Z`, `work`, `close Z`, `close Y`, `close X`.
8. **Capture stdout** — `capture()` is a `@contextmanager` that swaps `sys.stdout` for an `io.StringIO`, yields the buffer, and restores `sys.stdout` in a `finally`. Inside it print `hi` and `there`; after the block print `repr(buf.getvalue())`.
   Expected: `'hi\nthere\n'` (nothing else appears while capturing).

## Notes

- Task 5 prints a timing *property* (`elapsed >= 0.1: True`), not the exact elapsed time.
- Task 7 uses a regular `for` loop with `ExitStack.enter_context()` to enter a dynamic set of contexts; resources exit in reverse order.
- Task 8 restores `sys.stdout` in `finally`, including if the body raises.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Task Learnings

- A `with` block exits its context manager on both normal completion and exceptions; file objects are closed when the block ends.
- `__exit__` returning `True` suppresses the exception; returning `False` lets it propagate.
- `contextlib.suppress(SomeError)` suppresses only the specified exception type.
- Put generator-context-manager cleanup in `finally` around `yield` so cleanup runs if the body fails.
- Multiple contexts and `ExitStack` unwind in last-in, first-out order.
- Use a regular loop for side-effecting calls such as `ExitStack.enter_context()` rather than a discarded comprehension.
- Swapping process-global `sys.stdout` should always be paired with restoration in `finally`.

## Run

```powershell
python day_13_context_managers/day13_tasks.py
```

## Done When
- All tasks run and print the expected values
- `python day_13_context_managers/day13_tasks.py` completes successfully
- Commit message starts with `day13`
