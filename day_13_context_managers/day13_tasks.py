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
    # TODO: write "hello\nworld\n" to "day13_tmp.txt" using `with open(..., "w")`
    # TODO: read it back in a `with`, print [line.rstrip("\n") for line in f]
    # TODO: print f.closed after the block, then os.remove the file
    # Expected: ['hello', 'world'] | True
    pass


class Tag:
    # TODO: __enter__ prints "enter" and returns self
    # TODO: __exit__(self, exc_type, exc, tb) prints "exit" and returns False
    pass


def task2_class_manager():
    # TODO: with Tag(): print("inside")
    # Expected: enter | inside | exit
    pass


@contextmanager
def banner(title):
    # TODO: print f"== {title} ==", yield inside try, print "== end ==" in finally
    yield


def task3_contextmanager():
    # TODO: with banner("X"): print("body")
    # Expected: == X == | body | == end ==
    pass


def task4_suppress():
    # TODO: with suppress(ZeroDivisionError): print "before"; 1 / 0; print "skipped"
    # TODO: after the block print "done"
    # Expected: before | done
    pass


# ---------- Deeper problems ----------

class Timer:
    # TODO: __enter__ records time.perf_counter() and returns self
    # TODO: __exit__ stores self.elapsed = now - start, returns False
    pass


def task5_timer():
    # TODO: with Timer() as t: time.sleep(0.12)
    # TODO: print("elapsed >= 0.1:", t.elapsed >= 0.1)
    # Expected: elapsed >= 0.1: True
    pass


class Transaction:
    # TODO: __enter__ prints "BEGIN"
    # TODO: __exit__ prints "COMMIT" if exc_type is None else "ROLLBACK"; return False
    pass


def task6_transaction():
    # TODO: with Transaction(): print("insert row")
    # TODO: try: with Transaction(): print("insert bad"); raise ValueError("boom")
    #       except ValueError as e: print("caught:", e)
    # Expected: BEGIN | insert row | COMMIT | BEGIN | insert bad | ROLLBACK | caught: boom
    pass


@contextmanager
def res(name):
    # TODO: print f"open {name}", yield name inside try, print f"close {name}" in finally
    yield name


def task7_cleanup_order():
    # TODO: (a) with res("A"), res("B"): print("work")
    # TODO: (b) with ExitStack() as stack: enter_context(res(n)) for n in "X", "Y", "Z"; print("work")
    # Expected: open A | open B | work | close B | close A
    #           open X | open Y | open Z | work | close Z | close Y | close X
    pass


@contextmanager
def capture():
    # TODO: old = sys.stdout; buf = io.StringIO(); sys.stdout = buf
    #       try: yield buf   finally: sys.stdout = old
    yield None


def task8_capture_stdout():
    # TODO: with capture() as buf: print("hi"); print("there")
    # TODO: print(repr(buf.getvalue()))
    # Expected: 'hi\nthere\n'
    pass


if __name__ == "__main__":
    for task in (task1_with_open, task2_class_manager, task3_contextmanager, task4_suppress,
                 task5_timer, task6_transaction, task7_cleanup_order, task8_capture_stdout):
        print(f"--- {task.__name__} ---")
        task()
