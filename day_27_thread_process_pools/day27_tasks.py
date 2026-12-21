"""Day 27 tasks - Thread & Process Pools (concurrent.futures). Fill in each TODO, then run:
    python day_27_thread_process_pools/day27_tasks.py

Windows note: ProcessPoolExecutor needs the `if __name__ == "__main__":` guard (already
at the bottom) and worker functions defined at module top level (picklable).
"""
import time
from concurrent.futures import (
    ProcessPoolExecutor,
    ThreadPoolExecutor,
    TimeoutError as FutureTimeout,
    as_completed,
)


# ---------- Shared helpers (top-level so processes can pickle them) ----------

def slow_double(n):
    time.sleep(0.1)  # simulated I/O
    return n * 2


def square(n):
    return n * n  # pure CPU


def sleep_return(delay, label):
    time.sleep(delay)
    return label


def risky(n):
    if n % 3 == 0:
        raise ValueError(f"{n} is bad")
    return n * 10


def count_primes(bounds):
    # bounds is a (lo, hi) tuple -> count primes p with lo <= p < hi
    lo, hi = bounds
    # TODO: count primes in range(max(lo, 2), hi) with trial division up to sqrt(n)
    pass


# ---------- Warm-ups ----------

def task1_submit():
    # TODO: with ThreadPoolExecutor() as ex: future = ex.submit(slow_double, 21); print(future.result())
    # Expected: 42
    pass


def task2_map():
    # TODO: with ThreadPoolExecutor(max_workers=3) as ex: print(list(ex.map(slow_double, [1, 2, 3])))
    # Expected: [2, 4, 6]
    pass


def task3_timing():
    # TODO: time 5 sequential slow_double calls vs ex.map(slow_double, range(5)) with 5 workers
    # TODO: print(sequential >= 0.45, threaded < sequential / 2)   (use time.perf_counter())
    # Expected: True True   (sequential ~0.5s, threaded ~0.1s)
    pass


def task4_process_pool():
    # TODO: with ProcessPoolExecutor(max_workers=2) as ex: print(list(ex.map(square, [1, 2, 3, 4, 5])))
    # Expected: [1, 4, 9, 16, 25]
    pass


# ---------- Deeper problems ----------

def task5_as_completed():
    # TODO: delays = {"a": 0.3, "b": 0.1, "c": 0.2}
    #       submit sleep_return(delay, label) for each; print labels in COMPLETION order
    #       using [f.result() for f in as_completed(futures)]
    # Expected: ['b', 'c', 'a']
    pass


def task6_exceptions():
    # TODO: submit risky(n) for n in 1..6 (keep a dict {n: future})
    # TODO: loop in order; try f.result() -> ok list, except ValueError as e -> errors list (str(e))
    # TODO: print(ok, errors)
    # Expected: [10, 20, 40, 50] ['3 is bad', '6 is bad']
    pass


def task7_timeout_cancel():
    # TODO: with ThreadPoolExecutor(max_workers=1) as ex:
    #   f1 = submit(sleep_return, 0.4, "first"); f2 = submit(sleep_return, 0.4, "second")
    #   try f1.result(timeout=0.1) except FutureTimeout -> print("timed out")
    #   print(f2.cancel(), f2.cancelled())   # f2 is still queued, so cancel works
    #   print(f1.result())
    # Expected: timed out | True True | first
    pass


def parallel_map(fn, items, kind="thread", workers=4):
    # TODO: pick ThreadPoolExecutor if kind == "thread" else ProcessPoolExecutor
    # TODO: return list(executor.map(fn, items))
    pass


def task8_threads_vs_processes():
    # TODO: chunks = [(0, 2500), (2500, 5000), (5000, 7500), (7500, 10000)]
    # TODO: a = parallel_map(count_primes, chunks, "thread"); b = parallel_map(count_primes, chunks, "process")
    # TODO: print(a, b, sum(a), a == b)
    # Expected: [367, 302, 281, 279] [367, 302, 281, 279] 1229 True
    # (timing is not asserted: CPU-bound threads gain nothing because of the GIL)
    pass


if __name__ == "__main__":
    for task in (task1_submit, task2_map, task3_timing, task4_process_pool,
                 task5_as_completed, task6_exceptions, task7_timeout_cancel,
                 task8_threads_vs_processes):
        print(f"--- {task.__name__} ---")
        task()
