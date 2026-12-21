"""Day 06 tasks - None & Null Safety Guards. Fill in each TODO, then run:
    python day_06_null_safety_guards/day06_tasks.py
"""


# ---------- Warm-ups ----------

def task1_none_checks():
    values = [None, "", "   ", "abc"]
    # TODO: for each value print: is None?, truthy?, non-blank?
    # non-blank means: value is not None and value.strip() != ""
    pass


def task2_truthiness():
    values = [0, 0.0, "", " ", [], [0], {}, None, False]
    # TODO: print f"{v!r:>6} -> {bool(v)}" for each
    pass


def display_name(name):
    # TODO: return "Guest" when name is None or blank, else the name
    pass


def task3_defaults():
    # TODO: print display_name(None), display_name("  "), display_name("Asha")
    # Expected: Guest | Guest | Asha
    # TODO: show the `or` pitfall: count = 0; print(count or 10) vs
    #       print(count if count is not None else 10)   -> 10 vs 0
    pass


def find_user(users, user_id):
    # TODO: return the dict whose "id" == user_id, else None
    # Add return type hint: -> dict | None
    pass


def task4_find_user():
    users = [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
    # TODO: look up id 2 and id 9; print the name or "not found"
    pass


# ---------- Deeper problems ----------

def city_of(order):
    # TODO: rewrite with guard clauses (flat, early returns)
    # Original (nested):
    #   if order is not None:
    #       if order.get("customer") is not None:
    #           if order["customer"].get("address") is not None:
    #               return order["customer"]["address"].get("city")
    #   return None
    pass


def task5_guard_clauses():
    full = {"customer": {"address": {"city": "Pune"}}}
    no_addr = {"customer": {}}
    # TODO: print city_of(full), city_of(no_addr), city_of(None), city_of({})
    # Expected: Pune | None | None | None
    pass


def require_non_null(value, name):
    # TODO: raise ValueError(f"{name} must not be None") when value is None; else return value
    pass


def create_account(email, age):
    # TODO: use require_non_null for both; also raise ValueError if age < 0
    # return {"email": email, "age": age}
    pass


def task6_require_non_null():
    # TODO: print create_account("a@x.com", 30)
    # TODO: for (None, 30), ("a@x.com", None), ("a@x.com", -1) catch ValueError and print message
    pass


def task7_walrus():
    d = {"key": "value"}
    # TODO: (a) if (v := d.get("key")) is not None: print(v)   (also try a missing key)
    items = [1, 2, 3, 4]
    # TODO: (b) if (n := len(items)) > 2: print(f"{n} items")
    pass


def get_path(cfg, path, default=None):
    # TODO: walk dotted path "db.pool.size" through nested dicts.
    # Return default if any part is missing or an intermediate is not a dict.
    # IMPORTANT: stored 0 / False / "" must be returned as-is.
    pass


def task8_get_path():
    cfg = {"db": {"pool": {"size": 0, "debug": False}, "host": "localhost"}}
    # TODO: print get_path(cfg, "db.host")                 -> localhost
    #             get_path(cfg, "db.pool.size", 10)        -> 0   (not 10!)
    #             get_path(cfg, "db.pool.debug", True)     -> False
    #             get_path(cfg, "db.cache.ttl", 60)        -> 60
    #             get_path(cfg, "db.host.name", "n/a")     -> n/a (host is a str, not dict)
    pass


if __name__ == "__main__":
    for task in (task1_none_checks, task2_truthiness, task3_defaults, task4_find_user,
                 task5_guard_clauses, task6_require_non_null, task7_walrus, task8_get_path):
        print(f"--- {task.__name__} ---")
        task()
