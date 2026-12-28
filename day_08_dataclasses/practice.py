import json
from dataclasses import dataclass, FrozenInstanceError, field, replace, asdict

@dataclass
class Record:
    x: int
    y: int

r1: Record = Record(1,2)
print(r1)
print(f"{r1.x} : {r1.y}")
r1.x = 5
print(f"{r1.x} : {r1.y}")
print("----------------------------------------------------")
r2: Record = Record(5,2)
print(f"r1 == r2: {r1 == r2}")
print(f"id(r1): {id(r1)}, id(r2): {id(r2)}")
print(f"r1 is r2: {r1 is r2}")
print("----------------------------------------------------")

@dataclass
class User:
    name: str
    role: str = "guest"

print(User("Shital"))
print(User("Sumit","Admin"))
print("----------------------------------------------------")

@dataclass(frozen=True)
class P:
    x: int

p = P(1)
try:
    p.x = 2
except FrozenInstanceError as e:
    print(e)
print("----------------------------------------------------")

@dataclass
class Cart:
    items: list = field(default_factory=list)

a, b = Cart(), Cart()
a.items.append("a")
print(a.items, b.items)
print("----------------------------------------------------")

@dataclass
class Order:
    qty: int
    unit_price: float
    total: float = field(init=False, repr=True, compare=True)

    def __post_init__(self):
        if self.qty <= 0:
            raise ValueError("qty must be positive")
        self.total = self.qty * self.unit_price

o1 = Order(2,10.10)
o2 = Order(2,10.10)

print(Order(2,10.10))
try:
    print(Order(-1, 10))
except ValueError as e:
    print(e)
print(o1 == o2)
print("----------------------------------------------------")

@dataclass
class Circle:
    r: int
    l: int = field(compare=False)

c1 = Circle(5,1)
c2 = Circle(5,2)
print(f"c1 == c2(l is compare false): {c1 == c2}")

print("----------------------------------------------------")

@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int

vs = [Version(1, 2), Version(0, 9), Version(1, 0)]
print(sorted(vs))

print(replace(Version(1, 2), minor=5))    # Version(major=1, minor=5)   (like withMinor(5))

print(len({Version(1, 0), Version(1, 0)}))  # 1   (frozen gives hashing, equal values collapse)

print("----------------------------------------------------")

@dataclass
class Address:
    city: str
    zip: str

@dataclass
class Person:
    name: str
    address: Address
    password: str = field(default="x", repr= False)

p = Person("Sumit", Address("Thane", "401101"), "secret")
print(p)
print(asdict(p))

print(json.dumps(asdict(p)))