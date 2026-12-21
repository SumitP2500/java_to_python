# Day 14 — Dunder Methods

## Goal
Make your classes behave like built-ins (print, compare, hash, index, add, call) by implementing `__xxx__` "dunder" methods — Python's version of `toString`, `equals`, `hashCode`, `Comparable`, and operator overloading.

## Files

| File | Purpose |
| :--- | :--- |
| `day14_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `toString()` | `__str__` (readable) and `__repr__` (unambiguous, for debugging) |
| `equals(Object)` | `__eq__` |
| `hashCode()` | `__hash__` |
| `Comparable.compareTo` | `__lt__` (+ `@functools.total_ordering` for the rest) |
| `size()` / `list.get(i)` | `__len__` / `__getitem__` |
| `a.add(b)` (no operator overloading) | `__add__`, `__mul__`, `__radd__` |
| functional interface `apply(x)` | `__call__` → `obj(x)` |
| truthiness (no equivalent) | `__bool__` |

Rules: define `__eq__` → define `__hash__` too (Python sets `__hash__ = None` when you only define `__eq__`, so the object becomes unhashable); equal objects must have equal hashes; return `NotImplemented` (not `False`) for operand types you don't support; `print(x)` uses `__str__`, falling back to `__repr__`; lists/f-strings of objects show `__repr__`.
**Pitfall:** `__eq__` is NOT automatic — default `==` is identity (like Java without an `equals` override).

## Java vs Python Snippets

**toString -> `__str__` / `__repr__` (task 1)**
```java
record Point(int x, int y) {
    @Override public String toString() { return "(" + x + ", " + y + ")"; }
}
```
```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __str__(self):  return f"({self.x}, {self.y})"
    def __repr__(self): return f"Point(x={self.x}, y={self.y})"
```

**equals + hashCode -> `__eq__` + `__hash__` (tasks 2, 8)**
```java
@Override public boolean equals(Object o) {
    return o instanceof Point p && x == p.x && y == p.y;
}
@Override public int hashCode() { return Objects.hash(x, y); }
```
```python
def __eq__(self, other):
    return isinstance(other, Point) and (self.x, self.y) == (other.x, other.y)
def __hash__(self):
    return hash((self.x, self.y))
```

**size / get -> `__len__` / `__getitem__` (task 3)**
```java
class Playlist {
    private final List<String> tracks;
    int size() { return tracks.size(); }
    String get(int i) { return tracks.get(i); }
}
```
```python
class Playlist:
    def __init__(self, tracks): self.tracks = list(tracks)
    def __len__(self): return len(self.tracks)
    def __getitem__(self, i): return self.tracks[i]   # also gives p[-1], p[0:2], `in`, for-loops
```

**Operator overloading (tasks 4, 6)**
```java
// Java has no operator overloading: you must call methods
Vec sum = a.add(b);  Vec scaled = a.times(3);
```
```python
class Vector:
    def __add__(self, other): return Vector(self.x + other.x, self.y + other.y)
    def __mul__(self, k):     return Vector(self.x * k, self.y * k)
    __rmul__ = __mul__         # makes 3 * v work too
```

**Comparable -> `__lt__` + `total_ordering` (task 5)**
```java
record Version(int[] parts) implements Comparable<Version> {
    public int compareTo(Version o) { return Arrays.compare(parts, o.parts); }
}
```
```python
from functools import total_ordering

@total_ordering                      # derives <=, >, >= from __eq__ and __lt__
class Version:
    def __init__(self, text):
        self.key = tuple(int(p) for p in text.split("."))
    def __eq__(self, o): return self.key == o.key
    def __lt__(self, o): return self.key < o.key
```

**Functional interface -> `__call__` (task 7)**
```java
Function<Integer, Integer> triple = x -> x * 3;
triple.apply(4);                     // 12
```
```python
class Multiplier:
    def __init__(self, k): self.k = k
    def __call__(self, x): return x * self.k

triple = Multiplier(3)
triple(4)                            # 12; callable(triple) is True
```

## Tasks

1. **`__str__` / `__repr__`** — `Point(x, y)`. `str` gives `(1, 2)`, `repr` gives `Point(x=1, y=2)`. Print `Point(1, 2)`, `repr(Point(1, 2))`, and a list `[Point(1, 2)]`.
   Expected: `(1, 2)`, `Point(x=1, y=2)`, `[Point(x=1, y=2)]`.
2. **`__eq__` / `__hash__`** — Add both to `Point`. Print `Point(1, 2) == Point(1, 2)`, `len({Point(1, 2), Point(1, 2)})`, and `Point(1, 2) is Point(1, 2)`.
   Expected: `True 1 False`.
3. **`__len__` / `__getitem__`** — `Playlist(["a", "b", "c"])`. Print `len(p)`, `p[0]`, `p[-1]`, `p[0:2]`, `"b" in p`, `list(p)`.
   Expected: `3 a c ['a', 'b'] True ['a', 'b', 'c']`.
4. **`__add__` / `__mul__`** — `Vector(x, y)` with repr `Vector(x, y)`. Print `Vector(1, 2) + Vector(3, 4)`, `Vector(1, 2) * 3`, `3 * Vector(1, 2)` (needs `__rmul__`).
   Expected: `Vector(4, 6) Vector(3, 6) Vector(3, 6)`.
5. **Ordering** — `Version("1.10.0")` etc. with `@total_ordering`; compare numerically by `tuple(int)` parts. Sort `["1.10.0", "1.2.0", "1.2.10", "1.9"]`; print the sorted version strings and `max(...)`'s string; then `Version("1.2") <= Version("1.2.0")` and `Version("1.2") >= Version("1.2.0")`.
   Expected: `['1.2.0', '1.2.10', '1.9', '1.10.0'] 1.10.0`, then `True False` (`(1, 2) < (1, 2, 0)`, so `>=` is False).
6. **`__radd__` + `__bool__`** — `Money(amount)` with repr `Money(12)`. Make `sum([Money(5), Money(7)])` work (`sum` starts from `0`, so `__radd__` must accept `0`). `bool(Money(0))` is `False`. Print the sum, `bool(Money(0))`, `bool(Money(3))`, `sum([])`.
   Expected: `Money(12) False True 0`.
7. **`__call__`** — (a) `Multiplier(3)` used in `list(map(Multiplier(3), [1, 2, 3]))` plus `callable(Multiplier(3))`. (b) `Counter` whose call increments and returns an internal count; call it 3 times.
   Expected: `[3, 6, 9] True`, then `1 2 3`.
8. **Full value class** — `Frac(n, d=1)` normalised with `math.gcd`. Implement `+`, `==`, `<`, `__hash__`, `__repr__` (`Frac(5, 6)`), `__str__` (`5/6`). Print `Frac(1, 2) + Frac(1, 3)` (str), its repr, `Frac(2, 4) == Frac(1, 2)`, `len({Frac(2, 4), Frac(1, 2)})`; then `sorted([Frac(1, 2), Frac(1, 3), Frac(3, 4)])`.
   Expected: `5/6 Frac(5, 6) True 1`, then `[Frac(1, 3), Frac(1, 2), Frac(3, 4)]`.

## Notes

- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_14_dunder_methods/day14_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day14`
