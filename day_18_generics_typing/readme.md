# Day 18 — Generics & Typing

## Goal
Replace Java generics (`<T>`, `List<T>`, `Map<K, V>`) with Python type hints, `TypeVar`, `Generic`, and `Callable` — and understand that hints are checked by tools, not by the runtime.

## Files

| File | Purpose |
| :--- | :--- |
| `day18_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `List<String>`, `Map<String, Integer>` | `list[str]`, `dict[str, int]` (3.9+) |
| `<T> T first(List<T> xs)` | `def first(xs: list[T]) -> T` with `T = TypeVar("T")` |
| `class Box<T>` | `class Box(Generic[T])` |
| `<T extends Comparable<T>>` | `TypeVar("T", bound=...)` |
| `Optional<T>` | `Optional[T]` or `T \| None` (3.10+) |
| `Function<A, B>` / `Supplier<T>` | `Callable[[A], B]` / `Callable[[], T]` |
| `interface Shape` (structural use) | `Protocol` |
| PEP 695 (3.12+) | `def first[T](xs: list[T]) -> T`, `class Box[T]:` |

Rules: hints are **not enforced at runtime** — `first(5)` still runs; use `mypy`/`pyright`/IDE to check. No erasure surprises: `Box[int]()` is allowed but `T` is not available as a value. `from typing import ...` for `TypeVar`, `Generic`, `Callable`, `Optional`, `Protocol`.
**Pitfall:** a `TypeVar` must appear at least twice in a signature to be useful (`-> T` alone says nothing).

## Java vs Python Snippets

**Generic method (tasks 1, 6)**
```java
static <T> T first(List<T> items) {
    return items.get(0);
}
```
```python
from typing import TypeVar
T = TypeVar("T")

def first(items: list[T]) -> T:
    return items[0]

# Python 3.12+ (PEP 695), no TypeVar needed:
# def first[T](items: list[T]) -> T:
#     return items[0]
```

**Optional / functional interface (tasks 3, 4)**
```java
static <T> Optional<T> find(List<T> xs, Predicate<T> p) {
    return xs.stream().filter(p).findFirst();
}
static int applyTwice(Function<Integer, Integer> f, int x) { return f.apply(f.apply(x)); }
```
```python
from typing import Callable, Optional

def find(xs: list[T], p: Callable[[T], bool]) -> Optional[T]:
    for x in xs:
        if p(x):
            return x
    return None

def apply_twice(f: Callable[[int], int], x: int) -> int:
    return f(f(x))
```

**Generic class (tasks 5, 7)**
```java
class Box<T> {
    private final T value;
    Box(T value) { this.value = value; }
    <R> Box<R> map(Function<T, R> fn) { return new Box<>(fn.apply(value)); }
    T get() { return value; }
}
Box<Integer> b = new Box<>(3);
```
```python
from typing import Generic, Callable

class Box(Generic[T]):
    def __init__(self, value: T):
        self.value = value

    def map(self, fn: Callable[[T], V]) -> "Box[V]":
        return Box(fn(self.value))

b: Box[int] = Box(3)          # annotation only; Box(3) alone is fine too
```

**Bounded type (task 6)**
```java
static <T extends Comparable<T>> T maxOf(List<T> xs) {
    T best = xs.get(0);
    for (T x : xs) if (x.compareTo(best) > 0) best = x;
    return best;
}
```
```python
from typing import Protocol

class Comparable(Protocol):
    def __lt__(self, other, /) -> bool: ...

C = TypeVar("C", bound=Comparable)

def max_of(xs: list[C]) -> C:
    best = xs[0]
    for x in xs:
        if best < x:
            best = x
    return best
```

**Generic repository (tasks 7, 8)**
```java
class Repository<K, V> {
    private final Map<K, V> items = new LinkedHashMap<>();
    void add(K key, V value) { items.put(key, value); }
    Optional<V> get(K key) { return Optional.ofNullable(items.get(key)); }
}
```
```python
class Repository(Generic[K, V]):
    def __init__(self) -> None:
        self._items: dict[K, V] = {}

    def add(self, key: K, value: V) -> None:
        self._items[key] = value

    def get(self, key: K) -> Optional[V]:
        return self._items.get(key)
```

## Tasks

1. **Generic function** — `first(items: list[T]) -> T`. Call with `[3, 1, 2]` and `["a", "b"]`.
   Expected: `3`, `a`.
2. **Built-in generics** — `lengths(words: list[str]) -> dict[str, int]` using a dict comprehension. Call `lengths(["hi", "python"])`.
   Expected: `{'hi': 2, 'python': 6}`.
3. **Optional return** — `find(items, pred) -> Optional[T]`. `find([1, 3, 4, 5], is_even)` and `find([1, 3], is_even)`.
   Expected: `4`, `None`.
4. **Callable param** — `apply_twice(f, x)` returns `f(f(x))`. Call `apply_twice(lambda n: n * 2, 5)`.
   Expected: `20`.
5. **Generic class** — `Box(Generic[T])` with `map(fn)` returning a NEW `Box`, `get()`, and `__repr__`.
   `print(Box(3).map(lambda x: x * 2))` and `print(repr(Box(5).map(lambda x: x + 1).map(str).get()))`.
   Expected: `Box(6)`, `'6'`.
6. **Hand-written max_by** — `max_by(items, key)` loops itself (no `max(key=...)`), returns item with the largest key.
   `max_by(["pear", "fig", "banana"], key=len)` and `max_by([(1, "a"), (3, "b"), (2, "c")], key=lambda p: p[0])`.
   Expected: `banana`, `(3, 'b')`.
7. **`Repository[K, V]`** — `add`, `get` (None if missing), `remove` (bool), `all` (insertion order), `__len__`.
   Add `(1, "Asha")`, `(2, "Ravi")`; print `get(1)`, `get(9)`, `all()`, `len`, `remove(2)`, `remove(2)`, `len`.
   Expected: `Asha None ['Asha', 'Ravi'] 2 True False 1`.
8. **`LruCache[K, V]`** — capacity 2, backed by `OrderedDict` (`move_to_end`, `popitem(last=False)`). `put("a",1)`, `put("b",2)`, print `get("a")`; `put("c",3)` evicts `"b"`; print `get("b")` and `keys()`.
   Expected: `1`, then `None ['a', 'c']`.

## Notes

- `def fn[T](...)` and `class Box[T]` (PEP 695) need **Python 3.12+**; they appear in snippets only.
- Task stubs use `TypeVar` / `Generic`, which work on 3.10.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_18_generics_typing/day18_tasks.py
```

Optional: `pip install mypy` then `mypy day_18_generics_typing/day18_tasks.py` to see hints actually checked.

## Done When
- All tasks run and print the expected values
- Commit message starts with `day18`
