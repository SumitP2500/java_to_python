"""Day 12 tasks - Exceptions. Fill in each TODO, then run:
    python day_12_exceptions/day12_tasks.py
"""
from contextlib import contextmanager


# ---------- Warm-ups ----------

def safe_int(s):
    # TODO: try: return int(s)  except ValueError: return None
    pass


def task1_try_except():
    # TODO: print(safe_int("42"), safe_int("abc"))
    # Expected: 42 None
    pass


def divide(a, b):
    # TODO: return a / b; ZeroDivisionError -> "div by zero"; TypeError -> "bad types"
    pass


def task2_multiple_except():
    # TODO: print(divide(6, 3), divide(1, 0), divide("a", 1))
    # Expected: 2.0 div by zero bad types
    pass


def flow(fail):
    # TODO: try: print("try"); if fail: raise ValueError
    #       except ValueError: print("except") / else: print("else") / finally: print("finally")
    pass


def task3_else_finally():
    # TODO: flow(True); flow(False)
    # Expected (one per line): try | except | finally | try | else | finally
    pass


class InsufficientFunds(Exception):
    pass


def withdraw(balance, amount):
    # TODO: if amount > balance: raise InsufficientFunds(f"need {amount}, have {balance}")
    #       otherwise return balance - amount
    pass


def task4_custom_exception():
    # TODO: print(withdraw(100, 30)); try withdraw(100, 500) except InsufficientFunds as e: print(e)
    # Expected: 70 | need 500, have 100
    pass


# ---------- Deeper problems ----------

class AppError(Exception):
    pass


class ValidationError(AppError):
    # TODO: __init__(self, field, msg): super().__init__(f"{field}: {msg}"); self.field = field
    pass


class NotFoundError(AppError):
    pass


def validate(user):
    # TODO: if "@" not in user["email"]: raise ValidationError("email", "missing @")
    pass


def load(user_id):
    # TODO: if user_id != 1: raise NotFoundError(f"user {user_id}")
    pass


def handle(fn):
    # TODO: try: fn()
    #       except ValidationError as e -> return f"validation failed on {e.field}"
    #       except AppError as e        -> return f"app error: {e}"
    #       return "ok" otherwise  (specific except BEFORE general!)
    pass


def task5_hierarchy():
    # TODO: print(handle(lambda: validate({"email": "x"})), handle(lambda: load(2)), handle(lambda: load(1)))
    # Expected: validation failed on email app error: user 2 ok
    pass


class ConfigError(Exception):
    pass


def parse_port(text):
    # TODO: try: return int(text)  except ValueError as e: raise ConfigError("bad port") from e
    pass


def task6_chaining():
    # TODO: try parse_port("abc") except ConfigError as err:
    #       print(f"{err} | caused by {type(err.__cause__).__name__}"); print(err.__cause__)
    # Expected: bad port | caused by ValueError
    #           invalid literal for int() with base 10: 'abc'
    pass


class Tracker:
    def __init__(self, events):
        self.events = events

    def __enter__(self):
        # TODO: append "open" to self.events; return self
        pass

    def __exit__(self, exc_type, exc, tb):
        # TODO: if exc_type: append f"error:{exc_type.__name__}"; then append "close"
        # TODO: return exc_type is ValueError   (True suppresses the exception)
        pass


@contextmanager
def opened(events):
    # TODO: events.append("open"); try: yield  finally: events.append("close")
    yield


def task7_context_managers():
    # TODO: ev = []; with Tracker(ev): ev.append("work")  -> print(ev)
    # TODO: ev = []; with Tracker(ev): raise ValueError("boom")  -> print(ev, "after")
    # TODO: ev = []; with opened(ev): ev.append("work")  -> print(ev)
    # Expected: ['open', 'work', 'close']
    #           ['open', 'error:ValueError', 'close'] after
    #           ['open', 'work', 'close']
    pass


def retry(fn, attempts):
    # TODO: loop i in 1..attempts: try: return fn()  except RuntimeError: re-raise (bare `raise`) on the last attempt
    pass


def task8_retry():
    # TODO: define flaky() (fails on calls 1-2, returns "ok" on call 3) with a call counter
    #       print(retry(flaky, 3), calls)
    # TODO: define always_fail() with a counter; try retry(always_fail, 2) except RuntimeError:
    #       print("gave up after", calls)
    # Expected: ok 3 | gave up after 2
    pass


if __name__ == "__main__":
    for task in (task1_try_except, task2_multiple_except, task3_else_finally, task4_custom_exception,
                 task5_hierarchy, task6_chaining, task7_context_managers, task8_retry):
        print(f"--- {task.__name__} ---")
        task()
