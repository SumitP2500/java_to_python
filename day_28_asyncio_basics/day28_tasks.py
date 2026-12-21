"""Day 28 tasks - asyncio basics. Fill in each TODO, then run:
    python day_28_asyncio_basics/day28_tasks.py

Stubs use asyncio.run / gather / create_task so they work on Python 3.10+.
(asyncio.TaskGroup and asyncio.timeout() need 3.11+ - see the readme snippets.)
"""
import asyncio
import time


# ---------- Shared helpers (simulated API calls) ----------

async def hello():
    await asyncio.sleep(0.1)
    return "hi"


async def fetch_user(user_id):
    await asyncio.sleep(0.1)  # simulated network call
    return {"id": user_id, "name": f"user{user_id}"}


async def job():
    print("job start")
    await asyncio.sleep(0.1)
    print("job end")
    return 7


async def slow_call(delay):
    await asyncio.sleep(delay)
    return "done"


async def flaky(n):
    await asyncio.sleep(0.05)
    if n == 2:
        raise ValueError("bad 2")
    return n * 10


# ---------- Warm-ups ----------

async def task1_hello():
    # TODO: print(await hello())
    # Expected: hi
    pass


async def task2_sequential():
    # TODO: a = await fetch_user(1); b = await fetch_user(2); print([a["name"], b["name"]])
    # Expected: ['user1', 'user2']
    pass


async def task3_gather():
    # TODO: start = time.perf_counter()
    #       users = await asyncio.gather(*(fetch_user(i) for i in (1, 2, 3)))
    #       print([u["name"] for u in users], time.perf_counter() - start < 0.25)
    # Expected: ['user1', 'user2', 'user3'] True   (runs concurrently: ~0.1s, not 0.3s)
    pass


async def task4_create_task():
    # TODO: t = asyncio.create_task(job()); print("main continues"); print(await t)
    # Expected: main continues | job start | job end | 7
    # (create_task only schedules; job starts when main hits its first await)
    pass


# ---------- Deeper problems ----------

async def task5_timeout():
    # TODO: print(await asyncio.wait_for(slow_call(0.05), timeout=0.5))
    # TODO: try: await asyncio.wait_for(slow_call(1), timeout=0.1)
    #       except asyncio.TimeoutError: print("timeout")
    # Expected: done | timeout
    pass


async def task6_gather_errors():
    # TODO: results = await asyncio.gather(*(flaky(n) for n in (1, 2, 3)), return_exceptions=True)
    # TODO: build ["ok:10", "err:bad 2", "ok:30"] using isinstance(r, Exception)
    # Expected: ['ok:10', 'err:bad 2', 'ok:30']
    pass


async def task7_semaphore():
    # TODO: sem = asyncio.Semaphore(2); run 6 workers that do
    #       `async with sem:` -> active += 1, track max_active, await asyncio.sleep(0.1), active -= 1
    # TODO: print(max_active, elapsed >= 0.25)   (3 waves of 0.1s)
    # Expected: 2 True
    pass


async def task8_queue():
    # TODO: q = asyncio.Queue(); one producer puts 1..5 then two None sentinels;
    #       two consumers loop: x = await q.get(); stop on None; sleep 0.01; append x*x to a list
    # TODO: await asyncio.gather(producer(), consumer(), consumer()); print(sorted(results))
    # Expected: [1, 4, 9, 16, 25]
    pass


async def main():
    for task in (task1_hello, task2_sequential, task3_gather, task4_create_task,
                 task5_timeout, task6_gather_errors, task7_semaphore, task8_queue):
        print(f"--- {task.__name__} ---")
        await task()


if __name__ == "__main__":
    asyncio.run(main())
