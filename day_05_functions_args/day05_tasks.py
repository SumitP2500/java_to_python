"""Day 05 tasks - Functions & Arguments. Fill in each TODO, then run:
    python day_05_functions_args/day05_tasks.py
"""
import math

# ---------- Warm-ups ----------

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


def task1_default_args():
    # print greet("Asha"), greet("Asha", "Hi"), greet(greeting="Hey", name="Asha")
    print(greet("Asha"))
    print(greet("Asha", "Hi"))
    print(greet(greeting="Hey", name="Asha"))
    # Expected: Hello, Asha! | Hi, Asha! | Hey, Asha!


def divide(a, b):
    # return (quotient, remainder)
    return a // b, a % b


def task2_return_many():
    # q, r = divide(17, 5) -> print q, r
    q, r = divide(17, 5)
    print(q, r)
    # Expected: 3 2


def total(*nums):
    # return sum of all values
    return sum(nums)


def task3_args():
    # print total(), total(1, 2, 3), total(*[4, 5, 6])
    print(total())
    print(total(1, 2, 3))
    print(total(*[4, 5, 6]))
    # Expected: 0 6 15


def show(**opts):
    # print each "key=value"
    for key, value in opts.items():
        print(f"{key}={value}")


def task4_kwargs():
    # show(a=1, b=2) and show(**{"c": 3})
    show(a=1, b=2)
    show(**{"c": 3})


# ---------- Deeper problems ----------

def area(*dims):
    #       1 value  -> circle  (3.14159 * r * r)
    #       2 values -> rectangle (w * h)
    #       3 values -> triangle by Heron: s=(a+b+c)/2; sqrt(s(s-a)(s-b)(s-c))
    #       otherwise -> raise ValueError("need 1, 2 or 3 dimensions")
    if len(dims) == 1:
        r = dims[0]
        return 3.14159 * r * r
    
    elif len(dims) == 2:
        w, h = dims
        return w * h
    elif len(dims) == 3:
        a, b, c = dims
        s = (a + b + c) / 2
        return math.sqrt(s * (s-a) * (s-b) * (s-c))

    else:
        raise ValueError("need 1, 2 or 3 dimensions")


def task5_area():
    # print area(2), area(3, 4), area(3, 4, 5); catch ValueError for area()
    print(area(2))
    print(area(3, 4))
    print(area(3, 4, 5))
    try:
        area()
    except ValueError as e:
        print(e)

    # Expected approx: 12.56636 | 12 | 6.0 | error message


def connect(host, port=80, *, secure=False, timeout=30):
    # return f"{host}:{port} secure={secure} timeout={timeout}"
    return f"{host}:{port} secure={secure} timeout={timeout}"


def task6_keyword_only():
    # print connect("h", 443, secure=True)
    print(connect("h", 443, secure=True))
    # try connect("h", 443, True) in try/except TypeError and print the message
    try:
        connect("h", 443, True)
    except TypeError as e:
        print(e)


def add_item_buggy(item, bucket=[]):
    bucket.append(item)
    return bucket


def add_item_fixed(item, bucket=None):
    # fix using None default; create a new list when bucket is None
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


def task7_mutable_default():
    # call add_item_buggy("a"), ("b"), ("c") and print each result -> see the bug
    a = add_item_buggy("a")
    print(a)
    b = add_item_buggy("b")
    print(b)
    c = add_item_buggy("c")
    print(c)
    # do the same with add_item_fixed -> each result should be a fresh list
    # Expected fixed: ["a"] ["b"] ["c"]
    a1 = add_item_fixed("a")
    print(a1)
    b1 = add_item_fixed("b")
    print(b1)
    c1 = add_item_fixed("c")
    print(c1)


def build_url(base, *path, **query):
    # build_url("http://x.com", "api", "users", page=2, sort="name")
    #       -> "http://x.com/api/users?page=2&sort=name"
    #       build_url("http://x.com") -> "http://x.com"
    url = "/".join([base.rstrip("/"), *path])
    if query:
        url += "?"
        url += "&".join(f"{k}={v}" for k, v in query.items())
    return url
    # Hint: "/".join([base, *path]) and "&".join(f"{k}={v}" for k, v in query.items())


def task8_build_url():
    # print build_url("http://x.com", "api", "users", page=2, sort="name")
    print(build_url("http://x.com/", "api", "users", page=2, sort="name"))
    # print build_url("http://x.com")
    print(build_url("http://x.com"))


if __name__ == "__main__":
    for task in (task1_default_args, task2_return_many, task3_args, task4_kwargs,
                 task5_area, task6_keyword_only, task7_mutable_default, task8_build_url):
        print(f"--- {task.__name__} ---")
        task()
