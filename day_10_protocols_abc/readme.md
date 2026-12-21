# Day 10 — Protocols & ABCs

## Goal
Replace Java `interface` and `abstract class` with duck typing, `typing.Protocol` (structural), and `abc.ABC` (nominal).

## Files

| File | Purpose |
| :--- | :--- |
| `day10_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `interface Greeter` (implemented explicitly) | `class Greeter(Protocol)` — any class with the methods qualifies, no `implements` |
| `abstract class Shape` | `class Shape(ABC)` |
| `abstract double area();` | `@abstractmethod def area(self): ...` |
| abstract getter | `@property` + `@abstractmethod` |
| `new Shape()` compile error | `Shape()` raises `TypeError` at runtime |
| `x instanceof Closeable` | `isinstance(x, Closeable)` (Protocol needs `@runtime_checkable`) |
| `default` method in interface | concrete method in the ABC |

Rules: Python is duck typed — "if it has `quack()`, call it"; `Protocol` only matters to static checkers (mypy/pyright), nothing is enforced at runtime; `ABC` is enforced at **instantiation** (not at class definition).
**Runtime-check trap:** `isinstance(x, SomeProtocol)` only checks that the method names exist, not their signatures.
**Missing-method trap:** a subclass that forgets one abstract method can still be defined; the error appears when you call `Sub()`.

## Java vs Python Snippets

**Duck typing (task 1)**
```java
interface Quacker { String quack(); }
class Duck implements Quacker { public String quack() { return "Quack!"; } }
class Robot implements Quacker { public String quack() { return "Beep quack"; } }
```
```python
class Duck:
    def quack(self): return "Quack!"

class Robot:                       # no shared base class or interface needed
    def quack(self): return "Beep quack"

def make_it_quack(x):
    return x.quack()
```

**Abstract class (tasks 2, 3, 8)**
```java
abstract class Shape {
    abstract double area();
    String describe() { return getClass().getSimpleName() + " " + area(); }
}
// new Shape();   // compile error
```
```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @property
    @abstractmethod
    def name(self): ...

    @abstractmethod
    def area(self): ...

    def describe(self):                       # concrete "template" method
        return f"{self.name} with area {self.area()}"

Shape()          # TypeError: Can't instantiate abstract class Shape ...
```

**Interface -> Protocol (tasks 4, 7)**
```java
interface SupportsArea { double area(); }
static double total(List<? extends SupportsArea> shapes) {
    return shapes.stream().mapToDouble(SupportsArea::area).sum();
}
```
```python
from typing import Protocol

class SupportsArea(Protocol):
    def area(self) -> float: ...

def total(shapes: list[SupportsArea]) -> float:
    return sum(s.area() for s in shapes)      # Circle/Rect need NOT inherit from anything
```

**instanceof on interface (task 5)**
```java
if (item instanceof AutoCloseable c) c.close();
```
```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class Closeable(Protocol):
    def close(self) -> None: ...

if isinstance(item, Closeable):
    item.close()
```

**Strategy / plugin (task 6)**
```java
interface Exporter { String export(Map<String,Object> data); }
List<Exporter> exporters = List.of(new KvExporter(), new JsonExporter());
```
```python
class Exporter(ABC):
    name: str
    @abstractmethod
    def export(self, data) -> str: ...

for e in (KvExporter(), JsonExporter()):
    print(e.export_named(data))
```

**Repository + decorator (task 8)**
```java
interface Repository { void save(String k, int v); int get(String k); }
class AuditedRepository implements Repository {
    private final Repository inner;           // wraps any Repository
    ...
}
```
```python
class Audited(Repository):
    def __init__(self, inner: Repository):
        self.inner = inner
        self.log = []
    def get(self, k):
        self.log.append(f"get {k}")
        return self.inner.get(k)
```

## Tasks

1. **Duck typing** — `Duck.quack()` returns `"Quack!"`, `Robot.quack()` returns `"Beep quack"` (no common base). Loop over both and print the result.
   Expected: `Quack!`, `Beep quack`.
2. **ABC basics** — `Shape(ABC)` with abstract `area()`; `Square(n)` implements it. Catch `Shape()` and print `TypeError`; print `Square(3).area()`.
   Expected: `TypeError`, `9`.
3. **Abstract property + template method** — `Named(ABC)` with abstract property `name`, abstract `area()`, and concrete `describe()` returning `f"{self.name} with area {self.area()}"`. Subclass with `name = "square"` (a class attribute satisfies the abstract property) and `area()` returning `9`. Print `describe()`.
   Expected: `square with area 9`.
4. **Protocol** — `Greeter(Protocol)` with `greet() -> str`; unrelated classes `English` (`"Hello"`) and `Spanish` (`"Hola"`); `welcome(g: Greeter)` returns `g.greet()`. Print both on one line.
   Expected: `Hello Hola`.
5. **runtime_checkable** — `Closeable(Protocol)` with `close()`; class `Res(name)` whose `close()` prints `closed <name>`. Print `isinstance(42, Closeable)` and `isinstance(Res("x"), Closeable)`. Then `close_all(items)` closes every `Closeable` and returns the count; call with `[Res("a"), 42, Res("b"), "x"]` and print the count.
   Expected: `False True`, `closed a`, `closed b`, `2`.
6. **ABC with shared logic** — `Exporter(ABC)` with class attribute `name`, abstract `export(data)`, concrete `export_named(data)` → `f"{self.name}: {self.export(data)}"`. `KvExporter` (name `kv`) → `x=1;y=2`; `JsonExporter` (name `json`) → `json.dumps(data)`. Export `{"x": 1, "y": 2}` with both.
   Expected: `kv: x=1;y=2`, `json: {"x": 1, "y": 2}`.
7. **Structural typing across unrelated classes** — `SupportsArea(Protocol)`; unrelated `Circle(r)` (`3.14159*r*r`) and `Rect(w, h)`. `total_area(shapes)` returns `round(sum(...), 5)`. Print `total_area([Circle(2), Rect(2, 3)])`.
   Expected: `18.56636`.
8. **Repository + decorator** — `Repository(ABC)` with abstract `save(k, v)`, `get(k)` and concrete `get_or_default(k, default)` (catches `KeyError`). `InMemoryRepo` uses a dict. `AuditedRepo(inner)` is also a `Repository`; it logs `"save <k>"` / `"get <k>"` into `self.log` and delegates. With `r = AuditedRepo(InMemoryRepo())`: `r.save("a", 1)`; print `r.get("a")`, `r.get_or_default("z", 0)`, `r.log`. Finally, a subclass that implements only `save` — catch its instantiation and print `TypeError`.
   Expected: `1 0 ['save a', 'get a', 'get z']`, then `TypeError`.

## Notes

- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_10_protocols_abc/day10_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day10`
