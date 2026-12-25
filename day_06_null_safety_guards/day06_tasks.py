"""Day 06 tasks - None & Null Safety Guards. Fill in each TODO, then run:
    python day_06_null_safety_guards/day06_tasks.py
"""


# ---------- Warm-ups ----------

def task1_none_checks():
    values = [None, "", "   ", "abc"]
    # for each value print: is None?, truthy?, non-blank?
    # non-blank means: value is not None and value.strip() != ""
    for val in values:
        is_none = val is None
        is_truthy = bool(val)
        is_non_blank = not is_none and val.strip() != ""
        print(f"{repr(val)}, IsNone:{is_none}, IsTruthty: {is_truthy}, IsNonBlank: {is_non_blank}")


def task2_truthiness():
    values = [0, 0.0, "", " ", [], [0], {}, None, False]
    # print f"{v!r:>6} -> {bool(v)}" for each
    for v in values:
        print(f"{v!r:>6} -> {bool(v)}")


def display_name(name):
    # return "Guest" when name is None or blank, else the name
    return name if name is not None and name.strip() != "" else "Guest"


def task3_defaults():
    # print display_name(None), display_name("  "), display_name("Asha")
    print(display_name(None), display_name("  "), display_name("Asha"))
    # Expected: Guest | Guest | Asha

    # show the `or` pitfall: count = 0; print(count or 10) vs
    #       print(count if count is not None else 10)   -> 10 vs 0
    count = 0
    print(count or 10)
    print(count if count is not None else 10)

def find_user(users, user_id) -> dict | None:
    # return the dict whose "id" == user_id, else None
    # Add return type hint: -> dict | None
    return next((u for u in users if u.get("id") == user_id), None)


def task4_find_user():
    users = [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
    # look up id 2 and id 9; print the name or "not found"
    user = find_user(users, 2)
    print(user.get("name") if user is not None else "not found")
    user1 = find_user(users, 9)
    print(user1.get("name") if user1 is not None else "not found")


# ---------- Deeper problems ----------

def city_of(order) -> str | None:
    # rewrite with guard clauses (flat, early returns)
    # Original (nested):
    #   if order is not None:
    #       if order.get("customer") is not None:
    #           if order["customer"].get("address") is not None:
    #               return order["customer"]["address"].get("city")
    #   return None
    if order is None:
        return
    customer = order.get("customer")
    if customer is None:
        return
    address = customer.get("address")
    if address is None:
        return
    return address.get("city")

def task5_guard_clauses():
    full = {"customer": {"address": {"city": "Pune"}}}
    no_addr = {"customer": {}}
    # print city_of(full), city_of(no_addr), city_of(None), city_of({})
    print(f"{city_of(full)} | {city_of(no_addr)} | {city_of(None)} | {city_of({})}")
    # Expected: Pune | None | None | None


def require_non_null(value, name):
    # raise ValueError(f"{name} must not be None") when value is None; else return value
    if value is None:
        raise ValueError(f"{name} must not be None")
    else:
        return value


def create_account(email, age):
    # use require_non_null for both; also raise ValueError if age < 0
    # return {"email": email, "age": age}
    require_non_null(email, "email")
    require_non_null(age, "age")
    if age < 0:
        raise ValueError("age should not be less than 0")
    return {"email": email, "age": age}


def task6_require_non_null():
    # print create_account("a@x.com", 30)
    print(create_account("a@x.com", 30))

    # for (None, 30), ("a@x.com", None), ("a@x.com", -1) catch ValueError and print message
    try:
        create_account(None, 30)
    except ValueError as e:
        print(e)

    try:
        create_account("a@x.com", None)
    except ValueError as e:
        print(e)

    try:
        create_account("a@x.com", -1)
    except ValueError as e:
        print(e)


def task7_walrus():
    d = {"key": "value"}
    # (a) if (v := d.get("key")) is not None: print(v)   (also try a missing key)
    if(v := d.get("key")) is not None:
        print(v)

    items = [1, 2, 3, 4]
    # (b) if (n := len(items)) > 2: print(f"{n} items")
    if(n := len(items)) > 2:
        print(f"{n} items")



def get_path(cfg, path, default=None):
    # walk dotted path "db.pool.size" through nested dicts.
    # Return default if any part is missing or an intermediate is not a dict.
    # IMPORTANT: stored 0 / False / "" must be returned as-is.
    keys = path.split('.')
    current = cfg

    for key in keys:
        if not isinstance(current, dict):
            return default

        if key not in current:
            return default

        current = current[key]

    return current



def task8_get_path():
    cfg = {"db": {"pool": {"size": 0, "debug": False}, "host": "localhost"}}
    # TODO: print get_path(cfg, "db.host")                 -> localhost
    #             get_path(cfg, "db.pool.size", 10)        -> 0   (not 10!)
    #             get_path(cfg, "db.pool.debug", True)     -> False
    #             get_path(cfg, "db.cache.ttl", 60)        -> 60
    #             get_path(cfg, "db.host.name", "n/a")     -> n/a (host is a str, not dict)
    print(get_path(cfg, "db.host"))                     # -> localhost
    print(get_path(cfg, "db.pool.size", 10))            # -> 0   (not 10!)
    print(get_path(cfg, "db.pool.debug", True))         # -> False
    print(get_path(cfg, "db.cache.ttl", 60))            # -> 60
    print(get_path(cfg, "db.host.name", "n/a"))         # -> n/a (host is a str, not dict)


if __name__ == "__main__":
    for task in (task1_none_checks, task2_truthiness, task3_defaults, task4_find_user,
                 task5_guard_clauses, task6_require_non_null, task7_walrus, task8_get_path):
        print(f"--- {task.__name__} ---")
        task()
