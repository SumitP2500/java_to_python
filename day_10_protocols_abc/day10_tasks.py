"""Day 10 tasks - Protocols & ABCs. Fill in each TODO, then run:
    python day_10_protocols_abc/day10_tasks.py
"""

import json
from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable

# ---------- Warm-ups ----------

class Duck:
    def quack(self) -> str:
        return "Quack!"
    # def quack(self): return "Quack!"



class Robot:
    def quack(self) -> str:
        return "Beep quack"
    # def quack(self): return "Beep quack"


def task1_duck_typing():
    # for x in (Duck(), Robot()): print(x.quack())
    # Expected: Quack! | Beep quack
    for x in (Duck(), Robot()):
        print(x.quack())


class Shape(ABC):
    # @abstractmethod def area(self)
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    # _init__(self, n) and area() -> n * n
    def __init__(self, n: int):
        self.n = n
    
    def area(self):
        return self.n * self.n


def task2_abc_basics():
    # try Shape() except TypeError -> print "TypeError"; then print(Square(3).area())
    # Expected: TypeError | 9
    # try: # Just commenting because Pylance Type-Checking showing read
    #     Shape()
    # except TypeError as e:
    #     print("TypeError")
    
    print(Square(3).area())
    

class Named(ABC):
    # abstract property `name` (@property + @abstractmethod), abstract area()
    # concrete describe() -> f"{self.name} with area {self.area()}"
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def area(self) -> int:
        pass

    def describe(self) -> str:
        return f"{self.name} with area {self.area()}"


class NamedSquare(Named):
    # name = "square" (class attribute), area() returns 9
        @property
        def name(self) -> str:
            return "square"

        def area(self) -> int: 
            return 9


def task3_abstract_property():
    # print(NamedSquare().describe())
    # Expected: square with area 9
    print(NamedSquare().describe())


class Greeter(Protocol):
    def greet(self) -> str: ...


class English():
    # greet() -> "Hello"
    def greet(self) -> str:
        return "Hello"


class Spanish(Greeter):
    # greet() -> "Hola"
    def greet(self) -> str:
        return "Hola"


def welcome(g: Greeter):
    # return g.greet()
    return g.greet()


def task4_protocol():
    # print(welcome(English()), welcome(Spanish()))
    # Expected: Hello Hola
    print(welcome(English()), welcome(Spanish()))


# ---------- Deeper problems ----------

@runtime_checkable
class Closeable(Protocol):
    def close(self) -> None: ...


class Res:
    # __init__(self, name); close() prints f"closed {self.name}"
    def __init__(self, name) -> None:
        self.name = name

    def close(self) -> None:
        print(f"closed {self.name}")


def close_all(items):
    # close every item with isinstance(item, Closeable); return how many were closed
    close = 0
    for item in items:
        if isinstance(item, Closeable):
            item.close()
            close += 1
    return close
        

def task5_runtime_checkable():
    # print(isinstance(42, Closeable), isinstance(Res("x"), Closeable))
    # print(close_all([Res("a"), 42, Res("b"), "x"]))
    # Expected: False True | closed a | closed b | 2
    print(isinstance(42, Closeable), isinstance(Res("x"), Closeable))
    print(close_all([Res("a"), 42, Res("b"), "x"]))


class Exporter(ABC):
    name = ""

    # abstract export(self, data) -> str
    # concrete export_named(self, data) -> f"{self.name}: {self.export(data)}"

    @abstractmethod
    def export(self, data) -> str:
        pass

    def export_named(self, data) -> str:
        return f"{self.name}: {self.export(data)}"


class KvExporter(Exporter):
    # name = "kv"; export -> "x=1;y=2" (join f"{k}={v}" with ";")
    name = "kv"

    def export(self, data) -> str:
        return ";".join((f"{k}={v}" for k, v in data.items()))


class JsonExporter(Exporter):
    # name = "json"; export -> json.dumps(data)
    name = "json"

    def export(self, data) -> str:
        return json.dumps(data)


def task6_exporters():
    # for e in (KvExporter(), JsonExporter()): print(e.export_named({"x": 1, "y": 2}))
    # Expected: kv: x=1;y=2 | json: {"x": 1, "y": 2}
    for e in (KvExporter(), JsonExporter()): 
        print(e.export_named({"x": 1, "y": 2}))



class SupportsArea(Protocol):
    def area(self) -> float: ...


class Circle(SupportsArea):
    # __init__(self, r); area() -> 3.14159 * r * r
    def __init__(self, r: int) -> None:
        self.r = r

    def area(self) -> float:
        return 3.14159 * self.r * self.r

class Rect(SupportsArea):
    # __init__(self, w, h); area() -> w * h
    def __init__(self, w: int, h: int) -> None:
        self.w = w
        self.h = h

    def area(self) -> float:
        return self.w * self.h


def total_area(shapes) -> float:
    # return round(sum(s.area() for s in shapes), 5)
    return round(sum(s.area() for s in shapes), 5)


def task7_structural_typing():
    # print(total_area([Circle(2), Rect(2, 3)]))
    # Expected: 18.56636
    print(total_area([Circle(2), Rect(2, 3)]))


class Repository(ABC):
    # abstract save(self, k, v) and get(self, k)
    @abstractmethod
    def save(self, k: str, v: int):
        pass

    @abstractmethod
    def get(self, k: str) -> int:
        pass

    # concrete get_or_default(self, k, default): try self.get(k) except KeyError -> default
    def get_or_default(self, k: str, default):
        try:
            v = self.get(k)
            return v
        except KeyError as e:
            return default
    
class InMemoryRepo(Repository):

    # dict-backed save/get (get raises KeyError for a missing key)

    def __init__(self) -> None:
        self.d: dict[str, int] = {}


    def save(self, k: str, v: int):
        self.d[k] = v
    pass

    def get(self, k: str) -> int:
        if k in self.d:
            return self.d[k]
        else: 
            raise KeyError("Key not found")


class AuditedRepo(Repository):
    # __init__(self, inner): self.inner = inner; self.log = []
    def __init__(self, inner) -> None:
        self.inner = inner
        self.log = []
    
    # save/get append "save <k>" / "get <k>" to self.log, then delegate to inner
    def save(self, k: str, v: int):
        self.log.append(f"save {k}")
        return self.inner.save(k, v)
    
    def get(self, k: str) -> int:
        self.log.append(f"get {k}")
        return self.inner.get(k)


class SaveOnlyRepo(Repository):
    # implement save only (leave get abstract)
    def __init__(self) -> None:
        pass
    
    
    def save(self, k: str, v: int):
        pass


def task8_repository():
    # r = AuditedRepo(InMemoryRepo()); r.save("a", 1)
    # print(r.get("a"), r.get_or_default("z", 0), r.log)
    # try SaveOnlyRepo() except TypeError -> print "TypeError"
    # Expected: 1 0 ['save a', 'get a', 'get z'] | TypeError
    r = AuditedRepo(InMemoryRepo()); r.save("a", 1)
    print(r.get("a"), r.get_or_default("z", 0), r.log)
    # try:  # Just commenting because Pylance Type-Checking showing read
    #     SaveOnlyRepo() 
    # except TypeError as e: print("TypeError")
    pass


if __name__ == "__main__":
    for task in (task1_duck_typing, task2_abc_basics, task3_abstract_property, task4_protocol,
                 task5_runtime_checkable, task6_exporters, task7_structural_typing, task8_repository):
        try:
            print(f"--- {task.__name__} ---")
            task()
        except Exception as e:
            print(e)
