"""Day 11 tasks - Inheritance & MRO. Fill in each TODO, then run:
    python day_11_inheritance_mro/day11_tasks.py
"""
import json


# ---------- Warm-ups ----------

class Animal:
    # __init__(self, name); speak() -> "..."; describe() -> self.name
    def __init__(self, name) -> None:
        self.name = name

    def speak(self) -> str: return "..."

    def describe(self) -> str:
        return self.name

class Dog(Animal):
    # __init__(self, name, breed) -> call super().__init__(name), store breed
    def __init__(self, name, breed) -> None:
        super().__init__(name)
        self.breed = breed

    # speak() -> "Woof"
    def speak(self) -> str:
        return "Woof"

    def describe(self) -> str:
        return f"{super().describe()} the {self.breed}"
    # describe() -> f"{super().describe()} the {self.breed}"


def task1_extends_super():
    # print(Dog("Rex", "Lab").speak(), Animal("x").speak())
    print(Dog("Rex", "Lab").speak(), Animal("x").speak())
    # Expected: Woof ...


def task2_isinstance():
    # d = Dog("Rex", "Lab"); print(isinstance(d, Animal), issubclass(Dog, Animal), type(d) is Animal)
    d = Dog("Rex", "Lab"); print(isinstance(d, Animal), issubclass(Dog, Animal), type(d) is Animal)
    # Expected: True True False



def task3_super_method():
    # print(Dog("Rex", "Lab").describe())
    print(Dog("Rex", "Lab").describe())
    # Expected: Rex the Lab


class A:
    def hello(self) -> str:
        return "A"


class B(A):
    def hello(self) -> str:
        # return "B " + super().hello()
        return "B " + super().hello()


class C(A):
    def hello(self) -> str:
        return "C " + super().hello()


class D(B, C):
    def hello(self):
        return "D " + super().hello()


def task4_mro():
    print([c.__name__ for c in D.__mro__])
    # Expected: ['D', 'B', 'C', 'A', 'object']


# ---------- Deeper problems ----------

def task5_diamond():
    print(D().hello()); print(B().hello())
    # Expected: D B C A | B A



class JsonMixin:
    # to_json(self) -> json.dumps(self.__dict__)
    def to_json(self): return json.dumps(self.__dict__)


class TaxMixin:
    rate = 0.18
    def price_with_tax(self):
        return self.price * (1 + self.rate)
    # price_with_tax(self) -> self.price * (1 + self.rate)


class Base:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Product(JsonMixin, TaxMixin, Base):
    pass


def task6_mixins():
    p = Product("pen", 100)
    print(p.to_json())
    print(p.price_with_tax())

    print([c.__name__ for c in Product.__mro__])
    # Expected: {"name": "pen", "price": 100} | 118.0 | ['Product', 'JsonMixin', 'TaxMixin', 'Base', 'object']



class Named:
    # __init__(self, name, **kw): super().__init__(**kw) then self.name = name
    def __init__(self, name, **kw) -> None:
        super().__init__(**kw)
        self.name = name


class Aged:
    # __init__(self, age, **kw): super().__init__(**kw) then self.age = age
    def __init__(self, age, **kw) -> None:
        super().__init__(**kw)
        self.age = age


class Person(Named, Aged):
    pass


def task7_cooperative_init():
    # p = Person(name="Asha", age=30); print(p.name, p.age, [c.__name__ for c in Person.__mro__])
    p = Person(name="Asha", age=30)
    print(p.name, p.age, [c.__name__ for c in Person.__mro__])
    # Expected: Asha 30 ['Person', 'Named', 'Aged', 'object']


class Employee:
    # __init__(self, name, base); pay() -> self.base
    def __init__(self, name: str, base: int) -> None:
        self.name = name
        self.base = base

    def pay(self) -> float:
        return self.base


class Manager(Employee):
    # __init__(self, name, base, bonus) using super().__init__; pay() -> super().pay() + self.bonus

    def __init__(self, name: str, base: int, bonus: int) -> None:
        super().__init__(name, base)
        self.bonus = bonus

    def pay(self) -> float:
        return super().pay() + self.bonus

class Intern(Employee):
    # pay() -> super().pay() * 0.5
    def __init__(self, name: str, base: int) -> None:
        super().__init__(name, base)

    def pay(self) -> float:
        return super().pay() * 0.5


def task8_payroll():
    staff = [Employee("A", 1000), Manager("B", 2000, 500), Intern("C", 800)]
    print([e.pay() for e in staff]); print(sum(e.pay() for e in staff))
    # Expected: [1000, 2500, 400.0] | 3900.0


if __name__ == "__main__":
    for task in (task1_extends_super, task2_isinstance, task3_super_method, task4_mro,
                 task5_diamond, task6_mixins, task7_cooperative_init, task8_payroll):
        print(f"--- {task.__name__} ---")
        task()
