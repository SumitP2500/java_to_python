"""Day 16 tasks - yield & Iterators. Fill in each TODO, then run:
    python day_16_yield_iterators/day16_tasks.py
"""
from itertools import islice


# ---------- Warm-ups ----------

def countdown(n):
    # TODO: while n > 0: yield n; n -= 1
    return iter(())


def task1_basic_generator():
    # TODO: print(list(countdown(3)))
    # Expected: [3, 2, 1]
    pass


def task2_single_use():
    # TODO: g = countdown(3); print(list(g), list(g))
    # Expected: [3, 2, 1] []
    pass


def ab():
    # TODO: yield "a" then yield "b"
    return iter(())


def task3_manual_next():
    # TODO: g = ab(); print(next(g), next(g), next(g, "done"))
    # TODO: try: next(g)  except StopIteration: print("StopIteration")
    # Expected: a b done | StopIteration
    pass


class Countdown:
    def __init__(self, n):
        self.n = n

    # TODO: __iter__ returns self
    # TODO: __next__: if self.n <= 0 raise StopIteration; else decrement and return the old value


def task4_iterator_class():
    # TODO: print(list(Countdown(3)))    (works once __iter__/__next__ are written)
    # Expected: [3, 2, 1]
    pass


# ---------- Deeper problems ----------

def fib():
    # TODO: a, b = 0, 1; while True: yield a; a, b = b, a + b
    return iter(())


def task5_fibonacci():
    # TODO: print(list(islice(fib(), 10)))
    # Expected: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    pass


def flatten(items):
    # TODO: for item in items: if isinstance(item, list): yield from flatten(item) else: yield item
    return iter(())


def task6_yield_from():
    # TODO: print(list(flatten([1, [2, [3, 4]], 5])))
    # Expected: [1, 2, 3, 4, 5]
    pass


def running_avg():
    # TODO: total = count = 0; avg = None
    #       while True: value = yield avg; total += value; count += 1; avg = total / count
    return iter(())


def task7_send():
    # TODO: g = running_avg(); next(g); print(g.send(10), g.send(20), g.send(60))
    # Expected: 10.0 15.0 30.0
    pass


def source(lines):
    # TODO: for line in lines: print("read", line); yield line
    return iter(())


def errors(it):
    # TODO: yield only lines that start with "ERROR"
    return iter(())


def shout(it):
    # TODO: yield line.split()[1].upper() for each line
    return iter(())


def task8_pipeline():
    # TODO: p = shout(errors(source(["INFO start", "ERROR disk", "INFO ok", "ERROR net"])))
    # TODO: print("first:", next(p)); print("rest:", list(p))
    # Expected: read INFO start | read ERROR disk | first: DISK
    #           read INFO ok | read ERROR net | rest: ['NET']
    pass


if __name__ == "__main__":
    for task in (task1_basic_generator, task2_single_use, task3_manual_next, task4_iterator_class,
                 task5_fibonacci, task6_yield_from, task7_send, task8_pipeline):
        print(f"--- {task.__name__} ---")
        task()
