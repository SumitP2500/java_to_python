"""Day 11 tasks - Inheritance & MRO. Fill in each TODO, then run:
    python day_11_inheritance_mro/day11_tasks.py
"""
import json


# ---------- Warm-ups ----------

class Animal:
    # TODO: __init__(self, name); speak() -> "..."; describe() -> self.name
    pass


class Dog(Animal):
    # TODO: __init__(self, name, breed) -> call super().__init__(name), store breed
    # TODO: speak() -> "Woof"
    # TODO: describe() -> f"{super().describe()} the {self.breed}"
    pass


def task1_extends_super():
    # TODO: print(Dog("Rex", "Lab").speak(), Animal("x").speak())
    # Expected: Woof ...
    pass


def task2_isinstance():
    # TODO: d = Dog("Rex", "Lab"); print(isinstance(d, Animal), issubclass(Dog, Animal), type(d) is Animal)
    # Expected: True True False
    pass


def task3_super_method():
    # TODO: print(Dog("Rex", "Lab").describe())
    # Expected: Rex the Lab
    pass


class A:
    def hello(self):
        # TODO: return "A"
        pass


class B(A):
    def hello(self):
        # TODO: return "B " + super().hello()
        pass


class C(A):
    def hello(self):
        # TODO: return "C " + super().hello()
        pass


class D(B, C):
    def hello(self):
        # TODO: return "D " + super().hello()
        pass


def task4_mro():
    # TODO: print([c.__name__ for c in D.__mro__])
    # Expected: ['D', 'B', 'C', 'A', 'object']
    pass


# ---------- Deeper problems ----------

def task5_diamond():
    # TODO: print(D().hello()); print(B().hello())
    # Expected: D B C A | B A
    pass


class JsonMixin:
    # TODO: to_json(self) -> json.dumps(self.__dict__)
    pass


class TaxMixin:
    rate = 0.18

    # TODO: price_with_tax(self) -> self.price * (1 + self.rate)


class Base:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Product(JsonMixin, TaxMixin, Base):
    pass


def task6_mixins():
    # TODO: p = Product("pen", 100); print(p.to_json()); print(p.price_with_tax())
    # TODO: print([c.__name__ for c in Product.__mro__])
    # Expected: {"name": "pen", "price": 100} | 118.0 | ['Product', 'JsonMixin', 'TaxMixin', 'Base', 'object']
    pass


class Named:
    # TODO: __init__(self, name, **kw): super().__init__(**kw) then self.name = name
    pass


class Aged:
    # TODO: __init__(self, age, **kw): super().__init__(**kw) then self.age = age
    pass


class Person(Named, Aged):
    pass


def task7_cooperative_init():
    # TODO: p = Person(name="Asha", age=30); print(p.name, p.age, [c.__name__ for c in Person.__mro__])
    # Expected: Asha 30 ['Person', 'Named', 'Aged', 'object']
    pass


class Employee:
    # TODO: __init__(self, name, base); pay() -> self.base
    pass


class Manager(Employee):
    # TODO: __init__(self, name, base, bonus) using super().__init__; pay() -> super().pay() + self.bonus
    pass


class Intern(Employee):
    # TODO: pay() -> super().pay() * 0.5
    pass


def task8_payroll():
    # TODO: staff = [Employee("A", 1000), Manager("B", 2000, 500), Intern("C", 800)]
    # TODO: print([e.pay() for e in staff]); print(sum(e.pay() for e in staff))
    # Expected: [1000, 2500, 400.0] | 3900.0
    pass


if __name__ == "__main__":
    for task in (task1_extends_super, task2_isinstance, task3_super_method, task4_mro,
                 task5_diamond, task6_mixins, task7_cooperative_init, task8_payroll):
        print(f"--- {task.__name__} ---")
        task()
