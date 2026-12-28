# Day 08 — Dataclasses

## Goal
Replace Java POJOs, Lombok `@Data`, and records with `@dataclass` — auto `__init__`, `__repr__`, `__eq__`.

## Files

| File | Purpose |
| :--- | :--- |
| `day08_tasks.py` | Solutions for all tasks below (1–8). |
| `practice.py` | Scratch file for extra experiments with dataclasses. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| POJO + constructor + getters + `toString` | `@dataclass class P: x: int` |
| `record Point(int x, int y)` (immutable) | `@dataclass(frozen=True)` |
| `equals` / `hashCode` | generated `__eq__` (+ `__hash__` if `frozen=True`) |
| `Comparable<T>` | `@dataclass(order=True)` (compares field by field) |
| constructor validation / derived field | `__post_init__` |
| `new ArrayList<>()` field initializer | `field(default_factory=list)` |
| `with`-style copy (`withX`) | `dataclasses.replace(obj, x=5)` |
| Jackson `toMap` | `dataclasses.asdict(obj)` |

Rules: fields need type annotations (not enforced at runtime); fields with defaults must come after fields without; `==` compares fields, `is` compares identity.
**Mutable default trap:** `items: list = []` raises `ValueError` in a dataclass — use `field(default_factory=list)`.
**Hash trap:** `eq=True` without `frozen=True` makes instances unhashable (can't be set members or dict keys).

## Java vs Python Snippets

**POJO / record -> dataclass (tasks 1, 2, 3)**
```java
record Point(int x, int y) {}
new Point(1, 2).equals(new Point(1, 2));   // true
System.out.println(new Point(1, 2));       // Point[x=1, y=2]
```
```python
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

Point(1, 2) == Point(1, 2)   # True
print(Point(1, 2))           # Point(x=1, y=2)
```

**Immutability (task 4)**
```java
record P(int x) {}              // fields are final; no setters exist
```
```python
@dataclass(frozen=True)
class P:
    x: int

P(1).x = 5    # raises FrozenInstanceError
```

**Collection field + validation (tasks 5, 6)**
```java
class Cart {
    final List<String> items = new ArrayList<>();
}
record Order(int qty, double price) {
    Order { if (qty <= 0) throw new IllegalArgumentException("qty must be positive"); }
    double total() { return qty * price; }
}
```
```python
from dataclasses import dataclass, field

@dataclass
class Cart:
    items: list = field(default_factory=list)   # fresh list per instance

@dataclass
class Order:
    qty: int
    price: float
    total: float = field(init=False)            # not a constructor argument

    def __post_init__(self):                    # runs after generated __init__
        if self.qty <= 0:
            raise ValueError("qty must be positive")
        self.total = self.qty * self.price
```

**Ordering, copy, set membership (task 7)**
```java
record Version(int major, int minor) implements Comparable<Version> {
    public int compareTo(Version o) {
        return Comparator.comparingInt(Version::major)
                         .thenComparingInt(Version::minor).compare(this, o);
    }
}
Set<Version> s = new HashSet<>(List.of(new Version(1, 0)));
```
```python
from dataclasses import dataclass, replace

@dataclass(order=True, frozen=True)   # frozen -> hashable
class Version:
    major: int
    minor: int

sorted([Version(1, 2), Version(0, 9)])        # by major, then minor
replace(Version(1, 2), minor=5)               # Version(major=1, minor=5)
{Version(1, 0), Version(1, 0)}                # set of size 1
```

**Nested -> dict/JSON (task 8)**
```java
record Address(String city, String zip) {}
record Person(String name, Address address) {}
// Jackson: objectMapper.writeValueAsString(person)
```
```python
import json
from dataclasses import asdict

json.dumps(asdict(Person("Asha", Address("Pune", "411001"))))   # recurses into nested dataclasses
```

## Tasks

1. **Basic dataclass** — `Point(x, y)`. Print `Point(1, 2)`.
   Expected: `Point(x=1, y=2)`.
2. **Equality** — Print `Point(1, 2) == Point(1, 2)` and `a is b` for two such objects.
   Expected: `True False`.
3. **Defaults** — `User(name, role="guest")`. Print `User("Asha")` and `User("Ravi", "admin")`.
   Expected: `User(name='Asha', role='guest')`, `User(name='Ravi', role='admin')`.
4. **Frozen** — `@dataclass(frozen=True) class P: x: int`. Try `P(1).x = 5` in `try/except FrozenInstanceError` and print the exception class name.
   Expected: `FrozenInstanceError`.
5. **Mutable field** — `Cart(items=field(default_factory=list))`. Make two carts, append `"a"` to the first, print both `.items`. Then show that declaring `items: list = []` raises `ValueError` (catch it and print `ValueError`).
   Expected: `['a'] []`, then `ValueError`.
6. **`__post_init__`** — `Order(qty, unit_price)` with `total = field(init=False)` computed in `__post_init__`; `qty <= 0` raises `ValueError("qty must be positive")`. Print `Order(3, 2.5)`; catch `Order(0, 1)` and print the message.
   Expected: `Order(qty=3, unit_price=2.5, total=7.5)`, `qty must be positive`.
7. **Order + frozen + replace** — `Version(major, minor)` with `order=True, frozen=True`. Sort `[Version(1,2), Version(0,9), Version(1,0)]`; print the sorted list; print `replace(Version(1,2), minor=5)`; print the size of the set `{Version(1,0), Version(1,0)}`.
   Expected: `[Version(major=0, minor=9), Version(major=1, minor=0), Version(major=1, minor=2)]`, `Version(major=1, minor=5)`, `1`.
8. **Nested + asdict + hidden field** — `Address(city, zip)`, `Person(name, address, password="x")` where `password` uses `field(default="x", repr=False)`. Build `Person("Asha", Address("Pune", "411001"), "secret")`; print it, then print `asdict(p)`.
   Expected: `Person(name='Asha', address=Address(city='Pune', zip='411001'))`, then
   `{'name': 'Asha', 'address': {'city': 'Pune', 'zip': '411001'}, 'password': 'secret'}` (`repr=False` hides it from `print` only, not from `asdict`).

## Notes

- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_08_dataclasses/day08_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day08`
