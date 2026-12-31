# Day 11 — Inheritance & MRO

## Goal
Map Java single inheritance (`extends`, `super`, `@Override`) to Python, and understand multiple inheritance via the Method Resolution Order (MRO) and mixins.

## Files

| File | Purpose |
| :--- | :--- |
| `day11_tasks.py` | Completed exercises for inheritance, `super()`, MRO, mixins, cooperative initialization, and polymorphism. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `class Dog extends Animal` | `class Dog(Animal):` |
| `super(name)` in constructor | `super().__init__(name)` (explicit, not automatic) |
| `super.speak()` | `super().speak()` |
| `@Override` | nothing needed (just redefine the method) |
| every method is virtual | same — all methods are overridable |
| `instanceof` / `isAssignableFrom` | `isinstance(x, C)` / `issubclass(A, B)` |
| `getClass()` | `type(x)` |
| single class inheritance + interfaces | multiple inheritance; mixins for reusable behaviour |
| `final class` | `typing.final` (checker only) |

Rules: the parent `__init__` is **not** called automatically — call `super().__init__(...)` yourself; `C.__mro__` (or `C.mro()`) is the exact lookup order, built by C3 linearization (children before parents, left-to-right base order kept); `super()` means "next class in the MRO of the instance", not "the parent".
**Diamond trap:** in `class D(B, C)`, `super()` inside `B` calls `C` (not `A`) when `self` is a `D`.
**Cooperative `__init__`:** with multiple inheritance, accept `**kwargs` and pass them on via `super().__init__(**kwargs)`.

## Java vs Python Snippets

**extends, super, override (tasks 1, 3)**
```java
class Animal {
    protected final String name;
    Animal(String name) { this.name = name; }
    String speak() { return "..."; }
    String describe() { return name; }
}
class Dog extends Animal {
    private final String breed;
    Dog(String name, String breed) { super(name); this.breed = breed; }
    @Override String speak() { return "Woof"; }
    @Override String describe() { return super.describe() + " the " + breed; }
}
```
```python
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self): return "..."
    def describe(self): return self.name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)             # must be explicit
        self.breed = breed
    def speak(self): return "Woof"
    def describe(self): return f"{super().describe()} the {self.breed}"
```

**instanceof (task 2)**
```java
d instanceof Animal;                 // true
Animal.class.isAssignableFrom(Dog.class);   // true
d.getClass() == Animal.class;        // false
```
```python
isinstance(d, Animal)        # True
issubclass(Dog, Animal)      # True
type(d) is Animal            # False
```

**MRO and diamond (tasks 4, 5) — Java has no multiple class inheritance**
```java
interface A { default String hello() { return "A"; } }
interface B extends A { default String hello() { return "B " + A.super.hello(); } }
// Java makes you name the parent explicitly: A.super.hello()
```
```python
class A:
    def hello(self): return "A"
class B(A):
    def hello(self): return "B " + super().hello()
class C(A):
    def hello(self): return "C " + super().hello()
class D(B, C):
    def hello(self): return "D " + super().hello()

D.__mro__      # D, B, C, A, object
D().hello()    # "D B C A"  -- each super() hops to the next class in the MRO
```

**Mixin (task 6) — like an interface with default methods that also has state access**
```java
interface JsonSerializable {
    default String toJson() { return "{...}"; }   // can't see fields directly
}
```
```python
import json

class JsonMixin:
    def to_json(self):
        return json.dumps(self.__dict__)

class Product(JsonMixin, Base):    # mixins first, real base last
    ...
```

**Cooperative constructors (task 7)**
```java
class Person extends Named { Person(String name, int age) { super(name); this.age = age; } }
```
```python
class Named:
    def __init__(self, name, **kw):
        super().__init__(**kw)          # pass the rest along the MRO
        self.name = name

class Aged:
    def __init__(self, age, **kw):
        super().__init__(**kw)
        self.age = age

class Person(Named, Aged): pass
Person(name="Asha", age=30)
```

**Polymorphism (task 8)**
```java
List<Employee> staff = List.of(new Employee("A", 1000), new Manager("B", 2000, 500));
double total = staff.stream().mapToDouble(Employee::pay).sum();
```
```python
staff = [Employee("A", 1000), Manager("B", 2000, 500)]
total = sum(e.pay() for e in staff)      # each call dispatches to the right override
```

## Tasks

1. **extends + super** — `Animal(name)` with `speak()` → `"..."`; `Dog(Animal)` adds `breed`, calls `super().__init__`, overrides `speak()` → `"Woof"`. Print `Dog("Rex","Lab").speak()` and `Animal("x").speak()`.
   Expected: `Woof ...`.
2. **isinstance / issubclass** — For `d = Dog("Rex", "Lab")` print `isinstance(d, Animal)`, `issubclass(Dog, Animal)`, `type(d) is Animal`.
   Expected: `True True False`.
3. **super() in a method** — `Dog.describe()` returns `f"{super().describe()} the {self.breed}"` where `Animal.describe()` returns the name. Print `d.describe()`.
   Expected: `Rex the Lab`.
4. **MRO** — Classes `A`, `B(A)`, `C(A)`, `D(B, C)`. Print `[c.__name__ for c in D.__mro__]`.
   Expected: `['D', 'B', 'C', 'A', 'object']`.
5. **Diamond + super()** — Give `A`, `B`, `C`, `D` a `hello()`: `A` returns `"A"`; `B`, `C`, `D` return `"<own letter> " + super().hello()`. Print `D().hello()` and `B().hello()`.
   Expected: `D B C A`, `B A`. (Note `B().hello()` skips `C` — the MRO depends on the instance's class.)
6. **Mixins** — `JsonMixin.to_json()` → `json.dumps(self.__dict__)`; `TaxMixin` with `rate = 0.18` and `price_with_tax()` → `self.price * (1 + self.rate)`; `Base(name, price)`; `class Product(JsonMixin, TaxMixin, Base)`. For `Product("pen", 100)` print `to_json()`, `price_with_tax()`, and the MRO names.
   Expected: `{"name": "pen", "price": 100}`, `118.0`, `['Product', 'JsonMixin', 'TaxMixin', 'Base', 'object']`.
7. **Cooperative `__init__`** — `Named.__init__(self, name, **kw)` and `Aged.__init__(self, age, **kw)` each call `super().__init__(**kw)` *before* setting their field; `class Person(Named, Aged): pass`. Build `Person(name="Asha", age=30)`; print `p.name`, `p.age`, and `Person`'s MRO names.
   Expected: `Asha 30 ['Person', 'Named', 'Aged', 'object']`.
8. **Payroll polymorphism** — `Employee(name, base)` with `pay()` → `base`. `Manager(Employee)` adds `bonus`, `pay()` = `super().pay() + bonus`. `Intern(Employee)`: `pay()` = `super().pay() * 0.5`. Staff: `Employee("A",1000)`, `Manager("B",2000,500)`, `Intern("C",800)`. Print the list of pays and the total.
   Expected: `[1000, 2500, 400.0]`, `3900.0`.

## Notes

- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_11_inheritance_mro/day11_tasks.py
```

## Done When
- All tasks run and print the expected values
- `python day_11_inheritance_mro/day11_tasks.py` completes successfully
- Commit message starts with `day11`
