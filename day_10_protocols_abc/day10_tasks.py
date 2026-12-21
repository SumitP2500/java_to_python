"""Day 10 tasks - Protocols & ABCs. Fill in each TODO, then run:
    python day_10_protocols_abc/day10_tasks.py
"""
import json
from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


# ---------- Warm-ups ----------

class Duck:
    # TODO: def quack(self): return "Quack!"
    pass


class Robot:
    # TODO: def quack(self): return "Beep quack"
    pass


def task1_duck_typing():
    # TODO: for x in (Duck(), Robot()): print(x.quack())
    # Expected: Quack! | Beep quack
    pass


class Shape(ABC):
    # TODO: @abstractmethod def area(self)
    pass


class Square(Shape):
    # TODO: __init__(self, n) and area() -> n * n
    pass


def task2_abc_basics():
    # TODO: try Shape() except TypeError -> print "TypeError"; then print(Square(3).area())
    # Expected: TypeError | 9
    pass


class Named(ABC):
    # TODO: abstract property `name` (@property + @abstractmethod), abstract area()
    # TODO: concrete describe() -> f"{self.name} with area {self.area()}"
    pass


class NamedSquare(Named):
    # TODO: name = "square" (class attribute), area() returns 9
    pass


def task3_abstract_property():
    # TODO: print(NamedSquare().describe())
    # Expected: square with area 9
    pass


class Greeter(Protocol):
    def greet(self) -> str: ...


class English:
    # TODO: greet() -> "Hello"
    pass


class Spanish:
    # TODO: greet() -> "Hola"
    pass


def welcome(g: Greeter):
    # TODO: return g.greet()
    pass


def task4_protocol():
    # TODO: print(welcome(English()), welcome(Spanish()))
    # Expected: Hello Hola
    pass


# ---------- Deeper problems ----------

@runtime_checkable
class Closeable(Protocol):
    def close(self) -> None: ...


class Res:
    # TODO: __init__(self, name); close() prints f"closed {self.name}"
    pass


def close_all(items):
    # TODO: close every item with isinstance(item, Closeable); return how many were closed
    pass


def task5_runtime_checkable():
    # TODO: print(isinstance(42, Closeable), isinstance(Res("x"), Closeable))
    # TODO: print(close_all([Res("a"), 42, Res("b"), "x"]))
    # Expected: False True | closed a | closed b | 2
    pass


class Exporter(ABC):
    name = ""

    # TODO: abstract export(self, data) -> str
    # TODO: concrete export_named(self, data) -> f"{self.name}: {self.export(data)}"


class KvExporter(Exporter):
    # TODO: name = "kv"; export -> "x=1;y=2" (join f"{k}={v}" with ";")
    pass


class JsonExporter(Exporter):
    # TODO: name = "json"; export -> json.dumps(data)
    pass


def task6_exporters():
    # TODO: for e in (KvExporter(), JsonExporter()): print(e.export_named({"x": 1, "y": 2}))
    # Expected: kv: x=1;y=2 | json: {"x": 1, "y": 2}
    pass


class SupportsArea(Protocol):
    def area(self) -> float: ...


class Circle:
    # TODO: __init__(self, r); area() -> 3.14159 * r * r
    pass


class Rect:
    # TODO: __init__(self, w, h); area() -> w * h
    pass


def total_area(shapes):
    # TODO: return round(sum(s.area() for s in shapes), 5)
    pass


def task7_structural_typing():
    # TODO: print(total_area([Circle(2), Rect(2, 3)]))
    # Expected: 18.56636
    pass


class Repository(ABC):
    # TODO: abstract save(self, k, v) and get(self, k)
    # TODO: concrete get_or_default(self, k, default): try self.get(k) except KeyError -> default
    pass


class InMemoryRepo(Repository):
    # TODO: dict-backed save/get (get raises KeyError for a missing key)
    pass


class AuditedRepo(Repository):
    # TODO: __init__(self, inner): self.inner = inner; self.log = []
    # TODO: save/get append "save <k>" / "get <k>" to self.log, then delegate to inner
    pass


class SaveOnlyRepo(Repository):
    # TODO: implement save only (leave get abstract)
    pass


def task8_repository():
    # TODO: r = AuditedRepo(InMemoryRepo()); r.save("a", 1)
    # TODO: print(r.get("a"), r.get_or_default("z", 0), r.log)
    # TODO: try SaveOnlyRepo() except TypeError -> print "TypeError"
    # Expected: 1 0 ['save a', 'get a', 'get z'] | TypeError
    pass


if __name__ == "__main__":
    for task in (task1_duck_typing, task2_abc_basics, task3_abstract_property, task4_protocol,
                 task5_runtime_checkable, task6_exporters, task7_structural_typing, task8_repository):
        print(f"--- {task.__name__} ---")
        task()
