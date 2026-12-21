"""Day 08 tasks - Dataclasses. Fill in each TODO, then run:
    python day_08_dataclasses/day08_tasks.py
"""
from dataclasses import dataclass, field, asdict, replace, FrozenInstanceError


# ---------- Warm-ups ----------

@dataclass
class Point:
    # TODO: add fields x: int, y: int
    pass


def task1_basic():
    # TODO: print(Point(1, 2))
    # Expected: Point(x=1, y=2)
    pass


def task2_equality():
    # TODO: a = Point(1, 2); b = Point(1, 2); print(a == b, a is b)
    # Expected: True False
    pass


@dataclass
class User:
    # TODO: name: str, role: str = "guest"
    pass


def task3_defaults():
    # TODO: print(User("Asha")) and print(User("Ravi", "admin"))
    # Expected: User(name='Asha', role='guest') | User(name='Ravi', role='admin')
    pass


@dataclass(frozen=True)
class FrozenP:
    # TODO: x: int
    pass


def task4_frozen():
    # TODO: try: FrozenP(1).x = 5  except FrozenInstanceError as e: print(type(e).__name__)
    # Expected: FrozenInstanceError
    pass


# ---------- Deeper problems ----------

@dataclass
class Cart:
    # TODO: items: list with field(default_factory=list)
    pass


def task5_mutable_field():
    # TODO: c1, c2 = Cart(), Cart(); c1.items.append("a"); print(c1.items, c2.items)
    # TODO: try defining a dataclass with `items: list = []` inside try/except ValueError
    #       (define it inside the try block) and print "ValueError"
    # Expected: ['a'] [] | ValueError
    pass


@dataclass
class Order:
    # TODO: qty: int, unit_price: float, total: float = field(init=False)
    # TODO: __post_init__: qty <= 0 -> raise ValueError("qty must be positive"); else total = qty * unit_price
    pass


def task6_post_init():
    # TODO: print(Order(3, 2.5)); try Order(0, 1) and print the error message
    # Expected: Order(qty=3, unit_price=2.5, total=7.5) | qty must be positive
    pass


@dataclass(order=True, frozen=True)
class Version:
    # TODO: major: int, minor: int
    pass


def task7_order_replace():
    # TODO: print sorted([Version(1, 2), Version(0, 9), Version(1, 0)])
    # TODO: print replace(Version(1, 2), minor=5)
    # TODO: print len({Version(1, 0), Version(1, 0)})
    # Expected: [Version(major=0, minor=9), Version(major=1, minor=0), Version(major=1, minor=2)]
    #           Version(major=1, minor=5)
    #           1
    pass


@dataclass
class Address:
    # TODO: city: str, zip: str
    pass


@dataclass
class Person:
    # TODO: name: str, address: Address, password: str = field(default="x", repr=False)
    pass


def task8_nested_asdict():
    # TODO: p = Person("Asha", Address("Pune", "411001"), "secret"); print(p); print(asdict(p))
    # Expected: Person(name='Asha', address=Address(city='Pune', zip='411001'))
    #           {'name': 'Asha', 'address': {'city': 'Pune', 'zip': '411001'}, 'password': 'secret'}
    pass


if __name__ == "__main__":
    for task in (task1_basic, task2_equality, task3_defaults, task4_frozen,
                 task5_mutable_field, task6_post_init, task7_order_replace, task8_nested_asdict):
        print(f"--- {task.__name__} ---")
        task()
