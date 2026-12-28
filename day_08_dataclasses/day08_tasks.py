"""Day 08 tasks - Dataclasses. Fill in each TODO, then run:
    python day_08_dataclasses/day08_tasks.py
"""
from dataclasses import dataclass, field, asdict, replace, FrozenInstanceError
import json

# ---------- Warm-ups ----------

@dataclass
class Point:
    # add fields x: int, y: int
    x: int
    y: int


def task1_basic():
    # print(Point(1, 2))
    print(Point(1, 2))
    # Expected: Point(x=1, y=2)


def task2_equality():
    # a = Point(1, 2); b = Point(1, 2); print(a == b, a is b)
    a = Point(1, 2)
    b = Point(1, 2)
    print(a == b, a is b)
    # Expected: True False
    

@dataclass
class User:
    # name: str, role: str = "guest"
    name: str
    role: str = "guest"
 

def task3_defaults():
    # print(User("Asha")) and print(User("Ravi", "admin"))
    print(User("Asha"))
    print(User("Ravi", "admin"))
    # Expected: User(name='Asha', role='guest') | User(name='Ravi', role='admin')
    

@dataclass(frozen=True)
class FrozenP:
    # x: int
    x: int


def task4_frozen():
    # try: FrozenP(1).x = 5  except FrozenInstanceError as e: print(type(e).__name__)
    try: 
        FrozenP(1).x = 5  
    except FrozenInstanceError as e: 
        print(type(e).__name__)
    # Expected: FrozenInstanceError

# ---------- Deeper problems ----------

@dataclass
class Cart:
    items: list = field(default_factory=list)
    # items: list with field(default_factory=list)


def task5_mutable_field():
    # c1, c2 = Cart(), Cart(); c1.items.append("a"); print(c1.items, c2.items)
    c1, c2 = Cart(), Cart()
    c1.items.append("a")
    print(c1.items, c2.items)
    # try defining a dataclass with `items: list = []` inside try/except ValueError
    #       (define it inside the try block) and print "ValueError"
    try:
        @dataclass
        class A:
            items: list = []
    except ValueError as e:
        print(type(e).__name__)
    # Expected: ['a'] [] | ValueError
 

@dataclass
class Order:
    # qty: int, unit_price: float, total: float = field(init=False)
    qty: int
    unit_price: float
    total: float = field(init=False)

    #  __post_init__: qty <= 0 -> raise ValueError("qty must be positive"); else total = qty * unit_price
    def __post_init__(self):
        if self.qty <= 0:
            raise ValueError("qty must be positive")
        else:
            self.total = self.qty * self.unit_price


def task6_post_init():
    # print(Order(3, 2.5)); try Order(0, 1) and print the error message
    print(Order(3, 2.5))
    try:
        Order(0, 1)
    except ValueError as e:
        print(e)
    # Expected: Order(qty=3, unit_price=2.5, total=7.5) | qty must be positive


@dataclass(order=True, frozen=True)
class Version:
    # major: int, minor: int
    major: int
    minor: int
    

def task7_order_replace():
    # print sorted([Version(1, 2), Version(0, 9), Version(1, 0)])
    print(sorted([Version(1, 2), Version(0, 9), Version(1, 0)]))
    # print replace(Version(1, 2), minor=5)
    print(replace(Version(1, 2), minor=5))
    # print len({Version(1, 0), Version(1, 0)})
    print(len({Version(1, 0), Version(1, 0)}))
    # Expected: [Version(major=0, minor=9), Version(major=1, minor=0), Version(major=1, minor=2)]
    #           Version(major=1, minor=5)
    #           1


@dataclass
class Address:
    # city: str, zip: str
    city: str
    zip: str


@dataclass
class Person:
    # name: str, address: Address, password: str = field(default="x", repr=False)
    name: str
    address: Address
    password: str = field(default="x", repr=False)


def task8_nested_asdict():
    # p = Person("Asha", Address("Pune", "411001"), "secret"); print(p); print(asdict(p))
    p = Person("Asha", Address("Pune", "411001"), "secret")
    print(p)
    print(asdict(p))
    # Expected: Person(name='Asha', address=Address(city='Pune', zip='411001'))
    #           {'name': 'Asha', 'address': {'city': 'Pune', 'zip': '411001'}, 'password': 'secret'}
    print(json.dumps(asdict(p)))


if __name__ == "__main__":
    for task in (task1_basic, task2_equality, task3_defaults, task4_frozen,
                 task5_mutable_field, task6_post_init, task7_order_replace, task8_nested_asdict):
        print(f"--- {task.__name__} ---")
        task()
