# Day 27 — Thread & Process Pools

## Goal
Replace `ExecutorService` / `Future` with `concurrent.futures`, and learn when to pick threads (I/O-bound) vs processes (CPU-bound).

## Files

| File | Purpose |
| :--- | :--- |
| `day27_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `Executors.newFixedThreadPool(n)` | `ThreadPoolExecutor(max_workers=n)` |
| separate JVM / process (no pool in the JDK) | `ProcessPoolExecutor(max_workers=n)` |
| `ex.submit(callable)` → `Future<T>` | `ex.submit(fn, *args)` → `Future` |
| `future.get()` | `future.result()` |
| `future.get(1, TimeUnit.SECONDS)` | `future.result(timeout=1)` |
| `invokeAll(tasks)` | `list(ex.map(fn, items))` |
| `ExecutorCompletionService` | `as_completed(futures)` |
| `try (var ex = ...)` / `shutdown()` | `with ... as ex:` (waits for all tasks) |
| `ExecutionException` wrapper | original exception re-raised by `.result()` |

Rules: threads for I/O waits (network, disk, `sleep`); processes for CPU work. The GIL lets only one thread run Python bytecode at a time, so CPU-bound threads give no speed-up.
**Windows pitfall:** `ProcessPoolExecutor` starts workers by *spawning* a fresh interpreter that re-imports your file. Always keep pool code under `if __name__ == "__main__":` and define worker functions at module top level (no lambdas, no nested functions) so they can be pickled.
`future.cancel()` only works if the task has not started yet; a running task cannot be stopped.

## Java vs Python Snippets

**submit + get (task 1)**
```java
ExecutorService ex = Executors.newFixedThreadPool(4);
Future<Integer> f = ex.submit(() -> slowDouble(21));
System.out.println(f.get());     // blocks, throws checked exceptions
ex.shutdown();
```
```python
with ThreadPoolExecutor(max_workers=4) as ex:
    f = ex.submit(slow_double, 21)
    print(f.result())            # blocks
# leaving the with-block = shutdown() + wait
```

**invokeAll -> map (tasks 2, 3)**
```java
List<Callable<Integer>> jobs = List.of(() -> slowDouble(1), () -> slowDouble(2));
List<Future<Integer>> futures = ex.invokeAll(jobs);
for (Future<Integer> f : futures) System.out.println(f.get());
```
```python
with ThreadPoolExecutor(max_workers=3) as ex:
    results = list(ex.map(slow_double, [1, 2])) # input order kept
```

**Completion order (task 5)**
```java
CompletionService<String> cs = new ExecutorCompletionService<>(ex);
for (...) cs.submit(task);
for (int i = 0; i < n; i++) System.out.println(cs.take().get()); // first finished first
```
```python
futures = [ex.submit(sleep_return, d, k) for k, d in delays.items()]
for f in as_completed(futures):   # first finished first
    print(f.result())
```

**Exceptions (task 6)**
```java
try {
    f.get();
} catch (ExecutionException e) {
    System.out.println(e.getCause().getMessage()); // original is wrapped
}
```
```python
try:
    f.result()
except ValueError as e:          # original exception, no wrapper
    print(e)
```

**Timeout + cancel (task 7)**
```java
try {
    f1.get(100, TimeUnit.MILLISECONDS);
} catch (TimeoutException e) {
    System.out.println("timed out");
}
boolean cancelled = f2.cancel(false);   // true only if it had not started
```
```python
try:
    f1.result(timeout=0.1)
except concurrent.futures.TimeoutError:   # builtin TimeoutError only from 3.11
    print("timed out")
cancelled = f2.cancel()                   # True only if it had not started
```

**Process pool (tasks 4, 8) — Windows-safe skeleton**
```python
from concurrent.futures import ProcessPoolExecutor

def square(n):                    # top level -> picklable
    return n * n

if __name__ == "__main__":        # REQUIRED on Windows
    with ProcessPoolExecutor() as ex:
        print(list(ex.map(square, range(5))))
```

## Tasks

1. **submit** — `ex.submit(slow_double, 21)` then `.result()`.
   Expected: `42`.
2. **map** — `list(ex.map(slow_double, [1, 2, 3]))` with 3 workers.
   Expected: `[2, 4, 6]`.
3. **Timing** — time 5 sequential `slow_double` calls vs. `ex.map` with 5 workers; print `(sequential >= 0.45, threaded < sequential / 2)`.
   Expected: `True True` (sequential ~0.5 s, threaded ~0.1 s).
4. **Process pool** — `ProcessPoolExecutor(max_workers=2)` mapping `square` over `[1, 2, 3, 4, 5]`.
   Expected: `[1, 4, 9, 16, 25]`.
5. **as_completed** — submit `sleep_return(delay, label)` for `{"a": 0.3, "b": 0.1, "c": 0.2}`; print labels in finish order.
   Expected: `['b', 'c', 'a']`.
6. **Exceptions** — submit `risky(n)` for `n` in 1..6 (raises `ValueError("<n> is bad")` when `n % 3 == 0`, else returns `n * 10`). Read results in submit order, collecting successes and error messages.
   Expected: `[10, 20, 40, 50] ['3 is bad', '6 is bad']`.
7. **Timeout + cancel** — one worker, two 0.4 s tasks (`"first"`, `"second"`). Wait on the first with `timeout=0.1`, then cancel the queued second, then fetch the first.
   Expected: `timed out`, then `True True`, then `first`.
8. **Threads vs processes** — write `parallel_map(fn, items, kind, workers)`; count primes below 10000 in 4 chunks `(0,2500) (2500,5000) (5000,7500) (7500,10000)` with both `"thread"` and `"process"`.
   Expected: `[367, 302, 281, 279] [367, 302, 281, 279] 1229 True`. (Timing is not asserted — threads won't speed up CPU work.)

## Notes

- On Windows `ProcessPoolExecutor` needs the `if __name__ == "__main__":` guard and top-level (picklable) functions.
- Timing is checked as a property (e.g. threaded faster than half of sequential), never as exact seconds.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_27_thread_process_pools/day27_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day27`
