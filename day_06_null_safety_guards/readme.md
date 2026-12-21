# Day 06 — None & Null Safety Guards

## Goal
Replace `Optional<T>`, `Objects.requireNonNull()`, and nested null checks with `None`, `T | None`, truthiness, guard clauses, and `:=`.

## Files

| File | Purpose |
| :--- | :--- |
| `day06_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `null` | `None` (check with `is None` / `is not None`) |
| `Optional<String>` | `str \| None` type hint |
| `Optional.orElse("x")` | `v if v is not None else "x"` (or `v or "x"`, see pitfall) |
| `Objects.requireNonNull(x)` | `if x is None: raise ValueError(...)` |
| `Optional.map(...)` chaining | `a.b.c if a and a.b else None` (Python has no `?.`) |
| nested `if (x != null) {...}` | guard clause: `if x is None: return` |

Falsy values: `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `False`. Everything else is truthy — including `" "`.
**Pitfall:** `v or default` also replaces valid `0` / `""`. Use `is None` when those are valid.
**Walrus:** `if (n := len(items)) > 2:` assigns and tests in one line. Needs Python 3.8+.
`T | None` hints need Python 3.10+.

## Java vs Python Snippets

**Null / blank check (tasks 1, 3)**
```java
boolean nonBlank = value != null && !value.trim().isEmpty();
String name = (value == null || value.isBlank()) ? "Guest" : value;
```
```python
non_blank = value is not None and value.strip() != ""
name = "Guest" if value is None or value.strip() == "" else value
```

**Optional return (task 4)**
```java
static Optional<User> findUser(List<User> users, int id) {
    return users.stream().filter(u -> u.id() == id).findFirst();
}
String name = findUser(users, 9).map(User::name).orElse("not found");
```
```python
def find_user(users, user_id) -> dict | None:
    for u in users:
        if u["id"] == user_id:
            return u
    return None

user = find_user(users, 9)
name = user["name"] if user is not None else "not found"
```

**Nested null checks -> guard clauses (task 5)**
```java
static String cityOf(Order order) {
    if (order != null) {
        if (order.customer() != null) {
            if (order.customer().address() != null) {
                return order.customer().address().city();
            }
        }
    }
    return null;
}
```
```python
def city_of(order):
    if order is None:
        return None
    customer = order.get("customer")
    if customer is None:
        return None
    address = customer.get("address")
    if address is None:
        return None
    return address.get("city")
```

**requireNonNull (task 6)**
```java
this.email = Objects.requireNonNull(email, "email must not be null");
if (age < 0) throw new IllegalArgumentException("age must be >= 0");
```
```python
def require_non_null(value, name):
    if value is None:
        raise ValueError(f"{name} must not be None")
    return value

if age < 0:
    raise ValueError("age must be >= 0")
```

**Assign and test (task 7)**
```java
String v = map.get("key");
if (v != null) {
    System.out.println(v);
}
```
```python
if (v := d.get("key")) is not None:
    print(v)
```

**Default pitfall (tasks 3, 8)**
```java
int count = 0;
int c = (count != 0) ? count : 10;   // Java has no `or`; this is the buggy version
```
```python
count = 0
count or 10                           # 10  (0 is falsy -> replaced!)
count if count is not None else 10    # 0   (correct)
```

## Tasks

1. **None checks** — For `None`, `""`, `"   "`, `"abc"` print: is `None`?, truthy?, non-blank? (`value is not None and value.strip() != ""`).
   Expected truthy: `False`, `False`, `True`, `True`; non-blank: `False`, `False`, `False`, `True`.
2. **Truthiness table** — Print `bool(x)` for `0, 0.0, "", " ", [], [0], {}, None, False`.
   Expected: only `" "` and `[0]` are `True`.
3. **Defaults** — `display_name(name)` returns `"Guest"` for `None` or blank.
   Expected: `Guest`, `Guest`, `Asha`. Pitfall demo: with `count = 0`, `count or 10` → `10`, but `count if count is not None else 10` → `0`.
4. **Type hints** — `find_user(users, user_id) -> dict | None`. Look up id `2` and id `9`.
   Expected: `Ravi`, `not found`.
5. **Guard clauses** — Rewrite the nested `city_of(order)` (shown in the stub) as a flat function with early returns.
   Expected: `city_of(full)` → `Pune`; `city_of(no_addr)`, `city_of(None)`, `city_of({})` → `None`.
6. **requireNonNull** — `require_non_null(value, name)` raises `ValueError("<name> must not be None")`. `create_account(email, age)` uses it and also rejects negative age.
   Expected: valid call returns `{"email": "a@x.com", "age": 30}`; `(None, 30)` → `email must not be None`; `("a@x.com", None)` → `age must not be None`; `("a@x.com", -1)` → your own message.
7. **Walrus** — (a) `if (v := d.get("key")) is not None: print(v)` — try a present and a missing key. (b) `if (n := len(items)) > 2: print(f"{n} items")` for `[1, 2, 3, 4]`.
   Expected: `value`; `4 items`.
8. **Safe config reader** — `get_path(cfg, "db.pool.size", default=None)` walks a dotted path through nested dicts; returns `default` if any part is missing or an intermediate is not a dict. Stored `0`/`False`/`""` must be returned as-is.
   With `cfg = {"db": {"pool": {"size": 0, "debug": False}, "host": "localhost"}}`:
   `db.host` → `localhost`; `db.pool.size` (default 10) → `0`; `db.pool.debug` (default True) → `False`; `db.cache.ttl` (default 60) → `60`; `db.host.name` (default "n/a") → `n/a`.

## Run

```powershell
python day_06_null_safety_guards/day06_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day06`
