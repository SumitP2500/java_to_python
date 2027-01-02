"""Day 12 tasks - Exceptions. Run the completed exercises with:
    python day_12_exceptions/day12_tasks.py
"""
from contextlib import contextmanager


# ---------- Warm-ups ----------

def safe_int(s):
    # try: return int(s)  except ValueError: return None
    try:
        return int(s)
    except ValueError:
        return None


def task1_try_except():
    print(safe_int("42"), safe_int("abc"))
    # Expected: 42 None


def divide(a, b):
    # return a / b; ZeroDivisionError -> "div by zero"; TypeError -> "bad types"
    try:
        return a / b
    except ZeroDivisionError:
        return "div by zero"
    except TypeError:
        return "bad types"


def task2_multiple_except():
    print(divide(6, 3), divide(1, 0), divide("a", 1))
    # Expected: 2.0 div by zero bad types


def flow(fail):
    # try: print("try"); if fail: raise ValueError
    #       except ValueError: print("except") / else: print("else") / finally: print("finally")
    try:
        print("try")
        if fail:
            raise ValueError
    except ValueError:
        print("except")
    else:
        print("else")
    finally:
        print("finally")


def task3_else_finally():
    flow(True); flow(False)
    # Expected (one per line): try | except | finally | try | else | finally


class InsufficientFunds(Exception):
    pass


def withdraw(balance, amount):
    # Raise InsufficientFunds when the requested withdrawal exceeds the balance.
    if amount > balance:
        raise InsufficientFunds(f"need {amount}, have {balance}")
    else:
        return balance - amount



def task4_custom_exception():
    print(withdraw(100, 30));
    try:
        withdraw(100, 500)
    except InsufficientFunds as e:
        print(e)
    # Expected: 70 | need 500, have 100


# ---------- Deeper problems ----------

class AppError(Exception):
    pass


class ValidationError(AppError):
    def __init__(self, field, msg):
        super().__init__(f"{field}: {msg}")
        self.field = field



class NotFoundError(AppError):
    pass


def validate(user):
    if "@" not in user["email"]:
        raise ValidationError("email", "missing @")


def load(user_id):
    if user_id != 1:
        raise NotFoundError(f"user {user_id}")


def handle(fn):
    try:
        fn()
    except ValidationError as e:  return f"validation failed on {e.field}"
    except AppError as e: return f"app error: {e}"
    else: return "ok" #  (specific except BEFORE general!)


def task5_hierarchy():
    print(handle(lambda: validate({"email": "x"})), handle(lambda: load(2)), handle(lambda: load(1)))
    # Expected: validation failed on email app error: user 2 ok


class ConfigError(Exception):
    pass


def parse_port(text):
    try: return int(text)
    except ValueError as e:
        raise ConfigError("bad port") from e


def task6_chaining():
    try: parse_port("abc")
    except ConfigError as err:
        print(f"{err} | caused by {type(err.__cause__).__name__}")
        print(err.__cause__)
    # Expected: bad port | caused by ValueError
    #           invalid literal for int() with base 10: 'abc'


class Tracker:
    def __init__(self, events):
        self.events = events

    def __enter__(self):
        # append "open" to self.events; return self
        self.events.append("open")
        return self


    def __exit__(self, exc_type, exc, tb):
        if exc_type:
            self.events.append(f"error:{exc_type.__name__}")

        self.events.append("close")

        return exc_type is ValueError  # (True suppresses the exception)


@contextmanager
def opened(events):
    events.append("open");
    try:
        yield
    finally: events.append("close")



def task7_context_managers():
    ev = [];
    with Tracker(ev):
        ev.append("work")
    print(ev)
    ev = [];
    with Tracker(ev):
        raise ValueError("boom")
    print(ev, "after")
    ev = [];
    with opened(ev):
        ev.append("work")
    print(ev)
    # Expected: ['open', 'work', 'close']
    #           ['open', 'error:ValueError', 'close'] after
    #           ['open', 'work', 'close']



def retry(fn, attempts):
    for i in range(1,attempts+1):
        try:
            return fn()
        except RuntimeError:
            # re-raise (bare `raise`) on the last attempt
            if i==attempts:
                raise

# define flaky() (fails on calls 1-2, returns "ok" on call 3) with a call counter
call = 0
def flaky() -> str:
    global call
    call = (call + 1)
    if call == 3:
        return f"ok {call}"
    else:
        raise RuntimeError("Raise in ffirst two attempt")

# define always_fail()
always_fail_calls = 0
def always_fail():
    global always_fail_calls
    always_fail_calls += 1
    raise RuntimeError("Always fail")

def task8_retry():
    global call, always_fail_calls
    call = 0
    always_fail_calls = 0
    print(retry(flaky, 3))
    # define always_fail() with a counter; try retry(always_fail, 2) except RuntimeError:
    try:
        retry(always_fail, 2)
    except RuntimeError:
        print("gave up after", always_fail_calls)
    # Expected: ok 3 | gave up after 2


if __name__ == "__main__":
    for task in (task1_try_except, task2_multiple_except, task3_else_finally, task4_custom_exception,
                 task5_hierarchy, task6_chaining, task7_context_managers, task8_retry):
        print(f"--- {task.__name__} ---")
        task()
