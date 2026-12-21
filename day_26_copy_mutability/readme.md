# Day 26 — Copy & Mutability

## Goal
Understand that Python variables are references: aliasing, shallow vs deep copy, and the shared-mutable-state bugs Java developers hit.

## Files

| File | Purpose |
| :--- | :--- |
| `day26_tasks.py` | Starter stubs for all tasks below. Tasks 5-7 contain intentional bugs to fix. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `List<Integer> b = a;` (same object) | `b = a` (same object, no copy) |
| `new ArrayList<>(a)` (shallow) | `a.copy()`, `list(a)`, `a[:]`, `copy.copy(a)` |
| manual deep copy / serialization | `copy.deepcopy(a)` |
| `List.copyOf(a)`, `record` | `tuple(a)`, `frozen` dataclass, `dataclasses.replace` |
| `Collections.nCopies(3, new ArrayList<>())` | `[[]] * 3` (same shared object x3) |
| `static` mutable field | class attribute `tags = []` |
| `a == b` (same reference), `a.equals(b)` | `a is b` (same object), `a == b` (equal values) |

Rules: assignment never copies, it binds another name to the same object; `copy.copy` copies only the outer container, inner objects stay shared; `copy.deepcopy` copies recursively and keeps cycles and shared references intact (via a memo); immutable types (`int`, `str`, `tuple`, `frozenset`) are safe to share.
**Pitfalls:** `[[0] * 3] * 3` repeats ONE inner list; a class attribute holding a list is shared by every instance; functions mutate arguments in place (Day 05 default-arg trap is the same idea); a tuple is immutable only one level deep — `t[0] += [5]` mutates the inner list **and then** raises `TypeError`.

## Java vs Python Snippets

**Aliasing (task 1)**
```java
List<Integer> a = new ArrayList<>(List.of(1, 2, 3));
List<Integer> b = a;     // same object
b.add(4);
System.out.println(a + " " + (a == b));   // [1, 2, 3, 4] true
```
```python
a = [1, 2, 3]
b = a
b.append(4)
print(a, a is b)   # [1, 2, 3, 4] True
```

**Shallow vs deep copy (tasks 2, 3, 4)**
```java
List<List<Integer>> m = new ArrayList<>();
m.add(new ArrayList<>(List.of(1, 2)));
List<List<Integer>> shallow = new ArrayList<>(m);   // inner lists shared
shallow.get(0).set(0, 99);                          // m also shows 99
List<List<Integer>> deep = new ArrayList<>();
for (List<Integer> row : m) deep.add(new ArrayList<>(row));
```
```python
m = [[1, 2]]
shallow = copy.copy(m)       # inner lists shared
shallow[0][0] = 99           # m also shows 99
deep = copy.deepcopy(m)      # fully independent
```

**Repeated reference (task 5)**
```java
// Same bug shape: one ArrayList instance placed 3 times
List<List<Integer>> grid = Collections.nCopies(3, new ArrayList<>());
// Fix: create a new list per row
List<List<Integer>> ok = new ArrayList<>();
for (int i = 0; i < 3; i++) ok.add(new ArrayList<>());
```
```python
grid = [[0] * 3] * 3                      # BUG: 3 names for one row
ok = [[0] * 3 for _ in range(3)]          # fix: new row per iteration
```

**Shared class state (task 6)**
```java
class Basket {
    static List<String> tags = new ArrayList<>();   // shared by all instances (static)
}
class FixedBasket {
    private final List<String> tags = new ArrayList<>();   // per instance
}
```
```python
class Basket:
    tags = []                 # BUG: one list on the class

class FixedBasket:
    def __init__(self):
        self.tags = []        # one list per instance
```

**Avoid mutating arguments (task 7)**
```java
record Emp(String name, int salary) {}
static List<Emp> giveBonus(List<Emp> emps) {
    return emps.stream().map(e -> new Emp(e.name(), (int) (e.salary() * 1.1))).toList();
}
```
```python
def give_bonus(employees):
    return [{**e, "salary": int(e["salary"] * 1.1)} for e in employees]   # new dicts, input untouched
```

## Tasks

1. **Alias** — `a = [1, 2, 3]; b = a; b.append(4)`; print `a` and `a is b`.
   Expected: `[1, 2, 3, 4] True`.
2. **Shallow copies** — make copies via `.copy()`, `list()`, `[:]`, `copy.copy()`; append `9` to each; print `a`.
   Expected: `[1, 2, 3]`.
3. **Shallow nested** — `m = [[1, 2], [3, 4]]`, `m2 = copy.copy(m)`, `m2[0][0] = 99`; print `m` and `m[0] is m2[0]`.
   Expected: `[[99, 2], [3, 4]]` and `True`.
4. **deepcopy** — same as task 3 with `deepcopy`; print `m` and `m2`.
   Expected: `[[1, 2], [3, 4]] [[99, 2], [3, 4]]`.
5. **Fix `make_grid`** (bug: rows share one list) — then `grid = make_grid(3, 3); grid[0][0] = 1`.
   Expected after fix: `[[1, 0, 0], [0, 0, 0], [0, 0, 0]]` (before the fix all 3 rows show `1`).
6. **Fix `Basket.tags`** (bug: class attribute) — `p.add("x")`; print `p.tags, q.tags`.
   Expected after fix: `['x'] []` (before the fix: `['x'] ['x']`).
7. **Fix `give_bonus`** (bug: mutates input) — 10% bonus on `[{"name": "a", "salary": 100}, {"name": "b", "salary": 200}]`; print salaries of the original, then of the result.
   Expected after fix: `[100, 200] [110, 220]` (before: `[110, 220] [110, 220]`).
8. **deepcopy internals + tuple trap** — (a) deepcopy a dict that contains itself in a list: print `c["children"][0] is c, c is node`; (b) deepcopy `{"x": shared, "y": shared}`: print `dd["x"] is dd["y"], dd["x"] is shared`; (c) `t = ([1], 2); t[0] += [5]` inside `try/except TypeError`: print the error and `t`.
   Expected: `True False`, `True False`, `'tuple' object does not support item assignment ([1, 5], 2)`.

## Notes

- Tasks 5-7 ship with the bug in place on purpose; fix them. The 'before fix' outputs were reasoned, not run.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_26_copy_mutability/day26_tasks.py
```

## Done When
- All tasks run and print the expected values
- All three intentional bugs (tasks 5, 6, 7) are fixed
- Commit message starts with `day26`
