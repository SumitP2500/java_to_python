# Day 04 — Tuples & Unpacking

## Goal
Replace `Pair`, `Map.Entry`, and indexed loops with tuples, unpacking, `enumerate()`, and `zip()`.

## Files

| File | Purpose |
| :--- | :--- |
| `day04_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `Pair<A,B>` / `Map.Entry` | `(a, b)` tuple |
| temp variable swap | `a, b = b, a` |
| `for (int i...) list.get(i)` | `for i, v in enumerate(list)` |
| two parallel loops by index | `for a, b in zip(l1, l2)` |
| method returning a small object | `return a, b` then `x, y = f()` |
| `entry.getKey()/getValue()` | `for k, v in d.items()` |

Key rules: tuples are immutable (`t[0] = 1` → `TypeError`); a one-item tuple needs a comma `(5,)`; `zip` stops at the shortest input; tuples of hashable items work as dict keys.

## Java vs Python Snippets

**Pair / small record (tasks 1, 5)**
```java
record Stats(int min, int max, double avg) {}

static Stats stats(List<Integer> nums) {
    int min = Collections.min(nums);
    int max = Collections.max(nums);
    double avg = nums.stream().mapToInt(i -> i).average().orElse(0);
    return new Stats(min, max, avg);
}
Stats s = stats(nums);
System.out.println(s.min() + " " + s.max() + " " + s.avg());
```
```python
def stats(nums):
    return min(nums), max(nums), sum(nums) / len(nums)

lo, hi, avg = stats(nums)
print(lo, hi, avg)
```

**Swap (task 2)**
```java
int tmp = a;
a = b;
b = tmp;
```
```python
a, b = b, a
```

**Indexed loop (task 3)**
```java
for (int i = 0; i < fruits.size(); i++) {
    System.out.println((i + 1) + ". " + fruits.get(i));
}
```
```python
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")
```

**Parallel lists (tasks 4, 8)**
```java
Map<String, Integer> m = new LinkedHashMap<>();
for (int i = 0; i < Math.min(names.size(), scores.size()); i++) {
    m.put(names.get(i), scores.get(i));
}
```
```python
m = dict(zip(names, scores))      # zip stops at the shortest
```

**Composite key (task 7)**
```java
record CityDay(String city, String day) {}   // record gives equals/hashCode
Map<CityDay, Integer> counts = new HashMap<>();
counts.merge(new CityDay("Pune", "Mon"), 1, Integer::sum);
```
```python
counts = {}
key = ("Pune", "Mon")             # tuple is hashable, no class needed
counts[key] = counts.get(key, 0) + 1
```

## Tasks

1. **Basics** — Create `t = (1, "a")`, print each item, try `t[0] = 5` (catch `TypeError`), create a one-item tuple and print its type.
   Expected type: `<class 'tuple'>`.
2. **Unpacking** — Swap `a=1, b=2` without a temp. Unpack `(1, 2, 3, 4, 5)` into `first, *middle, last`.
   Expected: `1 [2, 3, 4] 5`.
3. **enumerate** — Print numbered fruits from `["apple", "banana", "cherry"]` with `enumerate(..., start=1)`.
   Expected: `1. apple`, `2. banana`, `3. cherry`.
4. **zip** — Combine `["Asha","Ravi","Meera"]` and `[90,75,82]` into a dict; print each as `name -> score`.
   Expected: `Asha -> 90`, `Ravi -> 75`, `Meera -> 82`.
5. **Min/max/avg** — `stats(nums)` returns `(min, max, avg)`. Unpack at the call site for `[4, 8, 15, 16, 23, 42]`.
   Expected: `4 42 18.0`.
6. **Nested unpacking** — For `[("Asha", (10, 20)), ("Ravi", (30, 40))]` print one line each using `for name, (x, y) in points`.
   Expected: `Asha at x=10, y=20`, `Ravi at x=30, y=40`.
7. **Tuples as keys** — Count visits per `(city, day)` from `[("Pune","Mon"), ("Mumbai","Mon"), ("Pune","Mon"), ("Pune","Tue"), ("Mumbai","Mon"), ("Pune","Mon")]`, then print the busiest pair (hint: `max(counts.items(), key=lambda kv: kv[1])`).
   Expected: `{("Pune","Mon"): 3, ("Mumbai","Mon"): 2, ("Pune","Tue"): 1}`, busiest `("Pune", "Mon")` with `3`.
8. **Parallel lists** — `ids=[1,2,3,4]`, `names=["Asha","Ravi"]`, `marks=[90,80,70]`.
   (a) `list(zip(ids, names, marks))` → `[(1,"Asha",90), (2,"Ravi",80)]` (stops at shortest).
   (b) `zip_longest(..., fillvalue="-")` keeps everything.
   (c) Split `[("a", 1), ("b", 2)]` back into two sequences with `zip(*pairs)`. Expected: `("a", "b")` and `(1, 2)`.

## Run

```powershell
python day_04_tuples_unpacking/day04_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day04`
