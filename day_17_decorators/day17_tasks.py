"""Day 17 tasks - Decorators. Fill in each TODO, then run:
    python day_17_decorators/day17_tasks.py
"""
import functools


# ---------- Warm-ups ----------

def shout(f):
    # TODO: def wrapper(*args, **kwargs): return f(*args, **kwargs).upper()
    #       return wrapper
    return f


@shout
def hi():
    return "hello"


def task1_simple_wrapper():
    # TODO: print(hi())
    # Expected: HELLO
    pass


def log(f):
    # TODO: @functools.wraps(f) wrapper that prints
    #       f"calling {f.__name__} with args={args} kwargs={kwargs}" and returns f(*args, **kwargs)
    return f


@log
def add(a, b=0):
    "Add two numbers."
    return a + b


def task2_log_with_args():
    # TODO: print(add(2, 3)); print(add(1, b=2))
    # Expected: calling add with args=(2, 3) kwargs={} | 5
    #           calling add with args=(1,) kwargs={'b': 2} | 3
    pass


def task3_wraps():
    # TODO: print(add.__name__, add.__doc__)   (needs @functools.wraps in log)
    # Expected: add Add two numbers.
    pass


def bold(f):
    # TODO: wrapper returning f"<b>{f(*args, **kwargs)}</b>" (use functools.wraps)
    return f


def italic(f):
    # TODO: wrapper returning f"<i>{f(*args, **kwargs)}</i>" (use functools.wraps)
    return f


@bold
@italic
def t():
    return "hi"


@italic
@bold
def t2():
    return "hi"


def task4_stacking():
    # TODO: print(t()); print(t2())
    # Expected: <b><i>hi</i></b> | <i><b>hi</b></i>
    pass


# ---------- Deeper problems ----------

def repeat(n):
    # TODO: three levels: repeat(n) -> decorator(f) -> wrapper(*args, **kwargs)
    #       wrapper calls f n times and returns the last result
    def decorator(f):
        return f
    return decorator


@repeat(3)
def say():
    print("hi")


def task5_decorator_with_args():
    # TODO: say()
    # Expected: hi | hi | hi
    pass


calls = 0


def memoize(f):
    # TODO: cache = {}; wrapper(n) returns cached value or computes f(n) and stores it
    return f


@memoize
def fib(n):
    global calls
    calls += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def task6_memoize():
    # TODO: print(fib(30), calls)
    # Expected: 832040 31
    pass


def retry(times):
    # TODO: for i in range(1, times + 1): try: return f(*args, **kwargs)
    #       except ValueError as e: print(f"attempt {i} failed: {e}"); if i == times: raise
    def decorator(f):
        return f
    return decorator


attempts = 0


@retry(3)
def flaky():
    global attempts
    attempts += 1
    if attempts < 3:
        raise ValueError("boom")
    return f"ok after {attempts}"


@retry(2)
def bad():
    raise ValueError("nope")


def task7_retry():
    # TODO: print(flaky())
    # TODO: try: bad()  except ValueError as e: print("gave up:", e)
    # Expected: attempt 1 failed: boom | attempt 2 failed: boom | ok after 3
    #           attempt 1 failed: nope | attempt 2 failed: nope | gave up: nope
    pass


registry = {}


def register(name):
    # TODO: decorator stores registry[name] = f and returns f unchanged
    def decorator(f):
        return f
    return decorator


@register("add")
def _add(a, b):
    return a + b


@register("mul")
def _mul(a, b):
    return a * b


def dispatch(name, *args):
    # TODO: if name not in registry: raise KeyError(f"unknown command: {name}")
    #       return registry[name](*args)
    pass


def task8_registry():
    # TODO: print(dispatch("add", 2, 3), dispatch("mul", 2, 3), sorted(registry))
    # TODO: try: dispatch("pow", 2, 3)  except KeyError as e: print(e.args[0])
    # Expected: 5 6 ['add', 'mul']
    #           unknown command: pow
    pass


if __name__ == "__main__":
    for task in (task1_simple_wrapper, task2_log_with_args, task3_wraps, task4_stacking,
                 task5_decorator_with_args, task6_memoize, task7_retry, task8_registry):
        print(f"--- {task.__name__} ---")
        task()
