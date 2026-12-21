# Day 28 — asyncio Basics

## Goal
Write `async`/`await` code for many concurrent I/O calls on one thread, as the Python counterpart of `CompletableFuture`.

## Files

| File | Purpose |
| :--- | :--- |
| `day28_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `CompletableFuture<T>` | coroutine / `asyncio.Task` |
| `supplyAsync(...).join()` | `await coro()` (inside `async def`) |
| `main` blocking at the end | `asyncio.run(main())` |
| `CompletableFuture.allOf(a, b)` | `await asyncio.gather(a(), b())` |
| `supplyAsync(...)` (starts now) | `asyncio.create_task(coro())` |
| `orTimeout(100, MILLISECONDS)` | `await asyncio.wait_for(coro(), timeout=0.1)` |
| `Thread.sleep` | `await asyncio.sleep(...)` |
| `Semaphore` | `asyncio.Semaphore` (`async with`) |
| `BlockingQueue` | `asyncio.Queue` |
| `StructuredTaskScope` (preview) | `asyncio.TaskGroup` (3.11+) |

Rules: `async def` makes a coroutine function; calling it only creates a coroutine object. `await` runs it. Everything runs on **one thread**; tasks switch only at an `await`, so no locks are needed for simple shared state.
**Pitfalls:** forgetting `await` (you get a coroutine object plus a "never awaited" warning); calling blocking code like `time.sleep()` or `requests.get()` freezes all tasks — use `await asyncio.sleep()` or `await asyncio.to_thread(blocking_fn)`; `await` is only legal inside `async def`; `asyncio.TimeoutError` is a different class from the built-in `TimeoutError` before 3.11.
`gather` keeps **input order** of results, not finish order.

## Java vs Python Snippets

**Hello coroutine (task 1)**
```java
CompletableFuture<String> f = CompletableFuture.supplyAsync(() -> {
    sleep(100);
    return "hi";
});
System.out.println(f.join());
```
```python
async def hello():
    await asyncio.sleep(0.1)
    return "hi"

print(asyncio.run(hello()))
```

**Sequential vs concurrent (tasks 2, 3)**
```java
// sequential: join each before starting the next
var a = fetchUser(1).join();
var b = fetchUser(2).join();

// concurrent: start all, then wait
var futures = List.of(fetchUser(1), fetchUser(2), fetchUser(3));
CompletableFuture.allOf(futures.toArray(new CompletableFuture[0])).join();
```
```python
a = await fetch_user(1)          # sequential: ~0.1s each
b = await fetch_user(2)

users = await asyncio.gather(    # concurrent: ~0.1s total
    fetch_user(1), fetch_user(2), fetch_user(3))
```

**Start now, await later (task 4)**
```java
CompletableFuture<Integer> f = CompletableFuture.supplyAsync(() -> job());
System.out.println("main continues");   // job already running on another thread
System.out.println(f.join());
```
```python
t = asyncio.create_task(job())   # scheduled, runs at main's next await
print("main continues")          # printed BEFORE "job start"
print(await t)
```

**Timeout (task 5)**
```java
try {
    slowCall().orTimeout(100, TimeUnit.MILLISECONDS).join();
} catch (CompletionException e) {
    if (e.getCause() instanceof TimeoutException) System.out.println("timeout");
}
```
```python
try:
    await asyncio.wait_for(slow_call(1), timeout=0.1)
except asyncio.TimeoutError:     # works on 3.10 and 3.11+
    print("timeout")

# 3.11+ only:
# async with asyncio.timeout(0.1):
#     await slow_call(1)
```

**Errors in a batch (task 6)**
```java
CompletableFuture<Integer> safe = f.exceptionally(ex -> -1);   // per-future recovery
```
```python
results = await asyncio.gather(*coros, return_exceptions=True)
for r in results:
    print("err" if isinstance(r, Exception) else "ok", r)
```

**Limit concurrency (task 7)**
```java
Semaphore sem = new Semaphore(2);
sem.acquire();
try { callApi(); } finally { sem.release(); }
```
```python
sem = asyncio.Semaphore(2)
async with sem:                  # acquire + release automatically
    await call_api()
```

**TaskGroup — Python 3.11+ only (structured concurrency)**
```python
async def main():
    async with asyncio.TaskGroup() as tg:       # 3.11+
        t1 = tg.create_task(fetch_user(1))
        t2 = tg.create_task(fetch_user(2))
    # block exits only when both are done; one failure cancels the other
    print(t1.result(), t2.result())
```

**Producer / consumer (task 8)**
```java
BlockingQueue<Integer> q = new LinkedBlockingQueue<>();
q.put(1);
int x = q.take();                // blocks a thread
```
```python
q = asyncio.Queue()
await q.put(1)
x = await q.get()                # suspends only this task
```

## Tasks

1. **Hello** — `await hello()` inside `asyncio.run`.
   Expected: `hi`.
2. **Sequential awaits** — await `fetch_user(1)` then `fetch_user(2)`; print their names.
   Expected: `['user1', 'user2']`.
3. **gather** — `gather` three `fetch_user` calls; print names and whether elapsed `< 0.25`.
   Expected: `['user1', 'user2', 'user3'] True`.
4. **create_task** — `t = create_task(job())`, print `"main continues"`, then `await t`.
   Expected: `main continues`, `job start`, `job end`, `7` (one per line).
5. **Timeout** — `wait_for(slow_call(0.05), 0.5)` returns normally; `wait_for(slow_call(1), 0.1)` times out.
   Expected: `done`, `timeout`.
6. **Errors in gather** — `gather(flaky(1), flaky(2), flaky(3), return_exceptions=True)` where `flaky(2)` raises `ValueError("bad 2")`; format each result as `ok:<value>` or `err:<message>`.
   Expected: `['ok:10', 'err:bad 2', 'ok:30']`.
7. **Semaphore** — 6 workers, `Semaphore(2)`, each holds the slot for `sleep(0.1)`; track the highest number running at once; print `(max_active, elapsed >= 0.25)`.
   Expected: `2 True`.
8. **Queue pipeline** — one producer puts `1..5` then two `None` sentinels; two consumers square each item (after `sleep(0.01)`) into a shared list; `gather` all three; print the sorted list.
   Expected: `[1, 4, 9, 16, 25]`.

## Notes

- `asyncio.TaskGroup` is **3.11+**; stubs use `gather` / `create_task`, which work on 3.10.
- Timing is checked as a property, not exact seconds.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_28_asyncio_basics/day28_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day28`
