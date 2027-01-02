"""Day 13 tasks - Context Managers. Fill in each TODO, then run:
    python day_13_context_managers/day13_tasks.py
"""
import contextlib
import io
import os
import sys
import time
from contextlib import contextmanager, suppress, ExitStack


# ---------- Warm-ups ----------

def task1_with_open():
    # write "hello\nworld\n" to "day13_tmp.txt" using `with open(..., "w")`
    # read it back in a `with`, print [line.rstrip("\n") for line in f]
    # print f.closed after the block, then os.remove the file
    # Expected: ['hello', 'world'] | True
    with open("day13_tmp.txt", "w") as f:
        f.write("hello\nworld\n")

    with open("day13_tmp.txt", "r") as f:
        print([l.rstrip("\n") for l in f])
        print(f"Inside block f obj state : {f.closed}")

    print(f"Outside block f obj state : {f.closed}")

    os.remove("day13_tmp.txt")


class Tag:
    # __enter__ prints "enter" and returns self
    # __exit__(self, exc_type, exc, tb) prints "exit" and returns False
    def __enter__(self):
        print("enter")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("exit")
        return False


def task2_class_manager():
    # with Tag(): print("inside")
    # Expected: enter | inside | exit
    with Tag():
        print("inside")


@contextmanager
def banner(title):
    # print f"== {title} ==", yield inside try, print "== end ==" in finally
    print(f"== {title} ==")
    try:
        yield
    finally:
        print("== end ==")


def task3_contextmanager():
    with banner("X"):
        print("body")
    # Expected: == X == | body | == end ==
    pass


def task4_suppress():
    # with suppress(ZeroDivisionError): print "before"; 1 / 0; print "skipped"
    # after the block print "done"
    # Expected: before | done
    with suppress(ZeroDivisionError):
        print("before")
        1 / 0
        print("skipped")

    print("done")

# ---------- Deeper problems ----------

class Timer:
    # __enter__ records time.perf_counter() and returns self
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    # __exit__ stores self.elapsed = now - start, returns False
    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        return False
    pass


def task5_timer():
    with Timer() as t:
        # print(t.start)
        time.sleep(0.12)
    print("elapsed >= 0.1:", t.elapsed >= 0.1)
    # Expected: elapsed >= 0.1: True


class Transaction:
    # __enter__ prints "BEGIN"
    def __enter__(self):
        print("BEGIN")
        return self

    # __exit__ prints "COMMIT" if exc_type is None else "ROLLBACK"; return False
    def __exit__(self, exc_type, exc, tb):
        print("COMMIT") if exc_type is None else print("ROLLBACK")
        return False


def task6_transaction():
    # Expected: BEGIN | insert row | COMMIT | BEGIN | insert bad | ROLLBACK | caught: boom

    with Transaction(): print("insert row")
    try:
        with Transaction():
            print("insert bad");
            raise ValueError("boom")
    except ValueError as e:
        print("caught:", e)


@contextmanager
def res(name):
    # print f"open {name}", yield name inside try, print f"close {name}" in finally
    print(f"open {name}")
    try:
        yield name
    finally:
        print(f"close {name}")


def task7_cleanup_order():
    # Expected: open A | open B | work | close B | close A
    #           open X | open Y | open Z | work | close Z | close Y | close X

    with res("A"), res("B"):
        print("work")

    with ExitStack() as stack:
        for n in ("X", "Y", "Z"):
            stack.enter_context(res(n))
        print("work")

@contextmanager
def capture():
    old = sys.stdout;
    buf = io.StringIO();
    sys.stdout = buf
    try:
        yield buf
    finally:
        sys.stdout = old
        # yield None


def task8_capture_stdout():
    # Expected: 'hi\nthere\n'

    with capture() as buf:
        print("hi");
        print("there")

    print(repr(buf.getvalue()))


if __name__ == "__main__":
    for task in (task1_with_open, task2_class_manager, task3_contextmanager, task4_suppress,
                 task5_timer, task6_transaction, task7_cleanup_order, task8_capture_stdout):
        print(f"--- {task.__name__} ---")
        task()
