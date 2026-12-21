# Day 17 — Decorators

## Goal
Wrap functions with `@decorator` to add logging, caching, retries, and registration — the Python counterpart of higher-order functions, annotations plus AOP, and Spring-style interceptors.

## Files

| File | Purpose |
| :--- | :--- |
| `day17_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `Function<A,B> logged(Function<A,B> f)` wrapper | `def logged(f): def wrapper(*a, **k): ...; return wrapper` |
| `@Transactional` / `@Cacheable` (annotation + proxy) | `@decorator` (the decorator itself runs the wrapping, no framework) |
| annotation with parameters `@Retry(times = 3)` | decorator factory `@retry(3)` (function returning a decorator) |
| `Map<String, Handler>` registry filled at startup | `@register("name")` stores the function in a dict |
| `Method.getName()` after proxying | `@functools.wraps(f)` keeps `__name__` / `__doc__` |
| `Collections.synchronizedMap` memo / Guava cache | `@functools.lru_cache` or own `@memoize` |

Rules: `@d` above `def f` means `f = d(f)`; `@d(args)` means `f = d(args)(f)`; the wrapper should accept `*args, **kwargs` and return the wrapped result; always add `@functools.wraps(f)`; stacked decorators apply bottom-up (the one nearest `def` wraps first) and so run outermost-first on the call.
**Pitfalls:** forgetting `return` in the wrapper makes every call return `None`; `@retry` without `(...)` passes the function as the argument; without `wraps`, `f.__name__` becomes `"wrapper"`.

## Java vs Python Snippets

**Wrapper function (tasks 1, 2)**
```java
static <T, R> Function<T, R> logged(String name, Function<T, R> f) {
    return arg -> {
        System.out.println("calling " + name + "(" + arg + ")");
        return f.apply(arg);
    };
}
Function<Integer, Integer> inc = logged("inc", x -> x + 1);
```
```python
def log(f):
    def wrapper(*args, **kwargs):
        print(f"calling {f.__name__} with args={args} kwargs={kwargs}")
        return f(*args, **kwargs)
    return wrapper

@log                       # same as: add = log(add)
def add(a, b=0):
    return a + b
```

**`functools.wraps` (task 3)**
```python
import functools

def log(f):
    @functools.wraps(f)    # copies __name__, __doc__ onto wrapper
    def wrapper(*args, **kwargs):
        return f(*args, **kwargs)
    return wrapper
```

**Stacking (task 4)**
```java
// Java: wrapping order is explicit
Supplier<String> s = bold(italic(() -> "hi"));   // <b><i>hi</i></b>
```
```python
@bold
@italic
def t():
    return "hi"            # t = bold(italic(t)) -> "<b><i>hi</i></b>"
```

**Annotation with parameters -> decorator factory (tasks 5, 7)**
```java
@Retention(RetentionPolicy.RUNTIME)
@interface Retry { int times() default 3; }      // does nothing until a framework reads it
@Retry(times = 3) void call() { ... }
```
```python
def repeat(n):                      # outer: takes the arguments
    def decorator(f):               # middle: takes the function
        @functools.wraps(f)
        def wrapper(*args, **kwargs):   # inner: runs on every call
            for _ in range(n):
                result = f(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say(): print("hi")
```

**Memoization (task 6)**
```java
private final Map<Integer, Long> cache = new HashMap<>();
long fib(int n) {
    if (n < 2) return n;
    return cache.computeIfAbsent(n, k -> fib(k - 1) + fib(k - 2));  // recursive update: ConcurrentModificationException on HashMap!
}
```
```python
def memoize(f):
    cache = {}                       # closure state, one dict per decorated function
    @functools.wraps(f)
    def wrapper(n):
        if n not in cache:
            cache[n] = f(n)
        return cache[n]
    return wrapper
# built in: @functools.lru_cache(maxsize=None)  (or @functools.cache on 3.9+)
```

**Registry (task 8)**
```java
Map<String, BinaryOperator<Integer>> commands = new HashMap<>();
commands.put("add", (a, b) -> a + b);
commands.put("mul", (a, b) -> a * b);
```
```python
registry = {}

def register(name):
    def decorator(f):
        registry[name] = f
        return f                     # return the ORIGINAL function, no wrapping needed
    return decorator

@register("add")
def add(a, b): return a + b
```

## Tasks

1. **Simple wrapper** — `shout(f)` returns a wrapper that upper-cases the string result of `f`. Decorate `hi()` returning `"hello"`; print `hi()`.
   Expected: `HELLO`.
2. **Log with args** — `log(f)` prints `calling <name> with args=<args> kwargs=<kwargs>` then returns `f`'s result. Decorate `add(a, b=0)`; print `add(2, 3)` and `add(1, b=2)`.
   Expected: `calling add with args=(2, 3) kwargs={}`, `5`, `calling add with args=(1,) kwargs={'b': 2}`, `3`.
3. **`functools.wraps`** — Give `add` a docstring `"Add two numbers."`, add `@functools.wraps(f)` in `log`, and print `add.__name__` and `add.__doc__` (comment out `wraps` once to see `wrapper` / `None`).
   Expected: `add Add two numbers.`.
4. **Stacking order** — `bold` wraps the result in `<b>...</b>`, `italic` in `<i>...</i>`. Define `t()` returning `"hi"` decorated `@bold` over `@italic`; define `t2()` with the order reversed. Print both.
   Expected: `<b><i>hi</i></b>`, `<i><b>hi</b></i>`.
5. **Decorator with arguments** — `repeat(n)` runs the function `n` times and returns the last result. `@repeat(3)` on `say()` that prints `hi`.
   Expected: `hi` printed 3 times.
6. **Memoize** — `memoize(f)` caches by the single argument `n`. Count real calls of a recursive `fib` with a module-level counter. Print `fib(30)` and the counter.
   Expected: `832040 31` (each `n` from 0 to 30 is computed once).
7. **Retry** — `retry(times)`: call `f`; on `ValueError` print `attempt <i> failed: <message>`; if it was the last attempt, re-raise. (a) `flaky()` raises `ValueError("boom")` for its first two calls, then returns `f"ok after {n}"` (`n` = call count); decorate with `@retry(3)` and print the result. (b) `@retry(2)` on `bad()` that always raises `ValueError("nope")`, called inside `try/except ValueError` printing `gave up: <message>`.
   Expected: `attempt 1 failed: boom`, `attempt 2 failed: boom`, `ok after 3`, `attempt 1 failed: nope`, `attempt 2 failed: nope`, `gave up: nope`.
8. **Command registry** — `register(name)` stores the function in `registry` and returns it unchanged. Register `"add"` (`a + b`) and `"mul"` (`a * b`). `dispatch(name, *args)` calls the stored function or raises `KeyError(f"unknown command: {name}")`. Print `dispatch("add", 2, 3)`, `dispatch("mul", 2, 3)`, `sorted(registry)` on one line; then catch the error for `dispatch("pow", 2, 3)` and print `e.args[0]`.
   Expected: `5 6 ['add', 'mul']`, then `unknown command: pow`.

## Notes

- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_17_decorators/day17_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day17`
