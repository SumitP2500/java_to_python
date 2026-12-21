"""Day 05 tasks - Functions & Arguments. Fill in each TODO, then run:
    python day_05_functions_args/day05_tasks.py
"""


# ---------- Warm-ups ----------

def greet(name, greeting="Hello"):
    # TODO: return f"{greeting}, {name}!"
    pass


def task1_default_args():
    # TODO: print greet("Asha"), greet("Asha", "Hi"), greet(greeting="Hey", name="Asha")
    # Expected: Hello, Asha! | Hi, Asha! | Hey, Asha!
    pass


def divide(a, b):
    # TODO: return (quotient, remainder)
    pass


def task2_return_many():
    # TODO: q, r = divide(17, 5) -> print q, r
    # Expected: 3 2
    pass


def total(*nums):
    # TODO: return sum of all values
    pass


def task3_args():
    # TODO: print total(), total(1, 2, 3), total(*[4, 5, 6])
    # Expected: 0 6 15
    pass


def show(**opts):
    # TODO: print each "key=value"
    pass


def task4_kwargs():
    # TODO: show(a=1, b=2) and show(**{"c": 3})
    pass


# ---------- Deeper problems ----------

def area(*dims):
    # TODO: 1 value  -> circle  (3.14159 * r * r)
    #       2 values -> rectangle (w * h)
    #       3 values -> triangle by Heron: s=(a+b+c)/2; sqrt(s(s-a)(s-b)(s-c))
    #       otherwise -> raise ValueError("need 1, 2 or 3 dimensions")
    pass


def task5_area():
    # TODO: print area(2), area(3, 4), area(3, 4, 5); catch ValueError for area()
    # Expected approx: 12.56636 | 12 | 6.0 | error message
    pass


def connect(host, port=80, *, secure=False, timeout=30):
    # TODO: return f"{host}:{port} secure={secure} timeout={timeout}"
    pass


def task6_keyword_only():
    # TODO: print connect("h", 443, secure=True)
    # TODO: try connect("h", 443, True) in try/except TypeError and print the message
    pass


def add_item_buggy(item, bucket=[]):
    bucket.append(item)
    return bucket


def add_item_fixed(item, bucket=None):
    # TODO: fix using None default; create a new list when bucket is None
    pass


def task7_mutable_default():
    # TODO: call add_item_buggy("a"), ("b"), ("c") and print each result -> see the bug
    # TODO: do the same with add_item_fixed -> each result should be a fresh list
    # Expected fixed: ["a"] ["b"] ["c"]
    pass


def build_url(base, *path, **query):
    # TODO: build_url("http://x.com", "api", "users", page=2, sort="name")
    #       -> "http://x.com/api/users?page=2&sort=name"
    #       build_url("http://x.com") -> "http://x.com"
    # Hint: "/".join([base, *path]) and "&".join(f"{k}={v}" for k, v in query.items())
    pass


def task8_build_url():
    # TODO: print build_url("http://x.com", "api", "users", page=2, sort="name")
    # TODO: print build_url("http://x.com")
    pass


if __name__ == "__main__":
    for task in (task1_default_args, task2_return_many, task3_args, task4_kwargs,
                 task5_area, task6_keyword_only, task7_mutable_default, task8_build_url):
        print(f"--- {task.__name__} ---")
        task()
