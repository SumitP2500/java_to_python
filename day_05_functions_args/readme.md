# Day 05 — Functions & Arguments

## Goal
Replace method overloading and varargs with default args, keyword args, `*args`, and `**kwargs`.

## Files

| File | Purpose |
| :--- | :--- |
| `day05_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| overloaded methods | one function with default values |
| `T... items` (varargs) | `*items` (a tuple) |
| builder / options map | `**opts` (a dict) |
| `f(list.toArray())` spread | `f(*items)`, `f(**opts)` |
| named parameters (not available) | `f(name="x")` |

Rules: required params first, then defaults; order `def f(a, b=1, *args, key=None, **kwargs)`; params after a bare `*` are keyword-only; no `return` → `None`.
**Mutable default trap:** `def f(x=[])` shares one list across all calls — use `x=None` and create the list inside.

## Java vs Python Snippets

**Overloads -> default argument (tasks 1, 5)**
```java
static String greet(String name) { return greet(name, "Hello"); }
static String greet(String name, String greeting) {
    return greeting + ", " + name + "!";
}
```
```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"
```

**Varargs (task 3)**
```java
static int total(int... nums) {
    int sum = 0;
    for (int n : nums) sum += n;
    return sum;
}
total(); total(1, 2, 3); total(new int[]{4, 5, 6});
```
```python
def total(*nums):
    return sum(nums)

total(); total(1, 2, 3); total(*[4, 5, 6])
```

**Options map -> kwargs (tasks 4, 8)**
```java
static void show(Map<String, Object> opts) {
    opts.forEach((k, v) -> System.out.println(k + "=" + v));
}
show(Map.of("a", 1, "b", 2));
```
```python
def show(**opts):
    for k, v in opts.items():
        print(f"{k}={v}")

show(a=1, b=2)
```

**Multiple return values (task 2)**
```java
record DivResult(int quotient, int remainder) {}
static DivResult divide(int a, int b) { return new DivResult(a / b, a % b); }
```
```python
def divide(a, b):
    return a // b, a % b

q, r = divide(17, 5)
```

**Mutable default trap (task 7) — no Java equivalent**
```java
// Java evaluates a fresh list each call:
static List<String> add(String item, List<String> bucket) {
    if (bucket == null) bucket = new ArrayList<>();
    bucket.add(item);
    return bucket;
}
```
```python
def add_item_buggy(item, bucket=[]):     # [] created ONCE, shared by all calls
    bucket.append(item)
    return bucket

def add_item_fixed(item, bucket=None):   # same idea as the Java version
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
```

## Tasks

1. **Default args** — `greet(name, greeting="Hello")`. Call with 1 arg, 2 args, and by keyword (`greeting="Hey", name="Asha"`).
   Expected: `Hello, Asha!`, `Hi, Asha!`, `Hey, Asha!`.
2. **Return many** — `divide(a, b)` returns `(quotient, remainder)`; unpack `divide(17, 5)`.
   Expected: `3 2`.
3. **`*args`** — `total(*nums)`. Call `total()`, `total(1, 2, 3)`, `total(*[4, 5, 6])`.
   Expected: `0`, `6`, `15`.
4. **`**kwargs`** — `show(**opts)` prints each `key=value`. Call `show(a=1, b=2)` and `show(**{"c": 3})`.
   Expected: `a=1`, `b=2`, `c=3`.
5. **Merge 3 overloads** — One `area(*dims)`: 1 value → circle (`3.14159*r*r`), 2 → rectangle, 3 → triangle by Heron's formula; otherwise raise `ValueError`.
   Expected: `area(2)` → `12.56636`, `area(3, 4)` → `12`, `area(3, 4, 5)` → `6.0`, `area()` → `ValueError`.
6. **Keyword-only** — `connect(host, port=80, *, secure=False, timeout=30)`. `connect("h", 443, secure=True)` works; `connect("h", 443, True)` raises `TypeError`.
7. **Mutable default trap** — `add_item_buggy(item, bucket=[])` called 3 times with `"a"`, `"b"`, `"c"` returns `['a']`, `['a','b']`, `['a','b','c']` (bug). Fix with `bucket=None`.
   Expected fixed: `['a']`, `['b']`, `['c']`.
8. **URL builder** — `build_url(base, *path, **query)`.
   `build_url("http://x.com", "api", "users", page=2, sort="name")` → `http://x.com/api/users?page=2&sort=name`.
   `build_url("http://x.com")` → `http://x.com` (no `?`).

## Run

```powershell
python day_05_functions_args/day05_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day05`
