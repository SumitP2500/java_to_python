# Day 15 — Generator Expressions & itertools

## Goal
Process data lazily with generator expressions and `itertools` — the Python counterpart of Java Streams (`Stream.iterate`, `limit`, `takeWhile`, `Collectors.groupingBy`).

## Files

| File | Purpose |
| :--- | :--- |
| `day15_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `IntStream.rangeClosed(1, 5).map(n -> n * n).sum()` | `sum(n * n for n in range(1, 6))` |
| `Stream.iterate(10, n -> n + 5).limit(4)` | `islice(count(10, 5), 4)` |
| `Stream.concat(a, b)` | `chain(a, b)` |
| nested `for` loops (cartesian product) | `product(a, b)` |
| hand-written subset / permutation code | `combinations(x, k)`, `permutations(x)` |
| `Collectors.groupingBy(f)` | `groupby(sorted(data, key=f), key=f)` |
| `Stream.takeWhile(p)` | `takewhile(p, it)` |
| running total (no direct equivalent) | `accumulate(it)` |

Rules: `(expr for x in it)` with round brackets is lazy and single-use; `[expr for ...]` builds the whole list. Most `itertools` functions return lazy iterators — wrap in `list(...)` to see values. `groupby` only groups CONSECUTIVE equal keys, and each group is a lazy view that dies when you advance — consume it with `list(...)` immediately.
**Pitfalls:** `groupby` on unsorted data gives repeated keys; a generator is exhausted after one pass; `itertools.batched` needs Python 3.12 (write it yourself with `islice`); `pairwise` needs 3.10+; `accumulate(..., initial=)` needs 3.8+.

## Java vs Python Snippets

**Lazy sum of squares (task 1)**
```java
int total = IntStream.rangeClosed(1, 5).map(n -> n * n).sum();   // 55
```
```python
total = sum(n * n for n in range(1, 6))   # 55, no intermediate list
squares = (n * n for n in range(1, 6))    # <class 'generator'>, nothing computed yet
```

**Infinite stream + limit (tasks 2, 6)**
```java
Stream.iterate(10, n -> n + 5).limit(4).toList();                 // [10, 15, 20, 25]
Stream.iterate(1, n -> n + 1).filter(n -> n % 2 == 0)
      .map(n -> n * n).takeWhile(n -> n < 100).toList();          // [4, 16, 36, 64]
```
```python
from itertools import count, islice, takewhile

list(islice(count(10, 5), 4))                                     # [10, 15, 20, 25]
list(takewhile(lambda x: x < 100, (n * n for n in count(1) if n % 2 == 0)))
```

**Combinatorics (tasks 3, 4)**
```java
for (String a : List.of("a", "b"))
    for (int b : List.of(1, 2))
        System.out.println(a + b);       // cartesian product, written by hand
```
```python
from itertools import product, combinations, permutations

list(product("ab", [1, 2]))              # [('a', 1), ('a', 2), ('b', 1), ('b', 2)]
list(combinations("abc", 2))             # [('a', 'b'), ('a', 'c'), ('b', 'c')]
len(list(permutations([1, 2, 3])))       # 6
```

**groupingBy -> groupby (task 5)**
```java
Map<Character, List<String>> byLetter = words.stream()
    .collect(Collectors.groupingBy(w -> w.charAt(0)));   // groups ALL equal keys, any order
```
```python
from itertools import groupby

key = lambda w: w[0]
for letter, grp in groupby(sorted(words, key=key), key=key):   # sort first!
    print(letter, list(grp))
```

**Running totals (task 7)**
```java
// Java: manual loop (or Collectors / a custom stateful collector)
int run = 0;
List<Integer> out = new ArrayList<>();
for (int n : List.of(3, 1, 4, 1, 5)) { run += n; out.add(run); }   // [3, 4, 8, 9, 14]
```
```python
from itertools import accumulate

list(accumulate([3, 1, 4, 1, 5]))            # [3, 4, 8, 9, 14]
list(accumulate([3, 1, 4, 1, 5], max))       # running max [3, 3, 4, 4, 5]
```

**Batching / sliding window (task 8)**
```java
// Java: manual index loop
for (int i = 0; i < list.size(); i += 3)
    System.out.println(list.subList(i, Math.min(i + 3, list.size())));
```
```python
from itertools import islice, pairwise

def batched(iterable, n):                    # itertools.batched is 3.12+
    it = iter(iterable)
    while batch := tuple(islice(it, n)):
        yield batch

list(pairwise([1, 4, 9, 16]))                # [(1, 4), (4, 9), (9, 16)]
```

## Tasks

1. **Generator expression** — Print `type((n * n for n in range(1, 6)))`, then `sum(n * n for n in range(1, 6))`.
   Expected: `<class 'generator'>`, `55`.
2. **`count` + `islice`** — First 4 values of `count(10, 5)` as a list.
   Expected: `[10, 15, 20, 25]`.
3. **`chain` and `zip`** — `chain([1, 2], [3], [4, 5])` as a list; `zip("abc", [1, 2, 3])` as a list.
   Expected: `[1, 2, 3, 4, 5]`, `[('a', 1), ('b', 2), ('c', 3)]`.
4. **Combinatorics** — `combinations("abc", 2)`, the count of `permutations([1, 2, 3])`, and `product("ab", [1, 2])`, each as a list/number.
   Expected: `[('a', 'b'), ('a', 'c'), ('b', 'c')]`, `6`, `[('a', 1), ('a', 2), ('b', 1), ('b', 2)]`.
5. **`groupby`** — `words = ["apple", "avocado", "banana", "blueberry", "cherry", "apricot"]`. (a) Sort by first letter then group; print `letter list(group)` per line. (b) Without sorting, print only the list of keys to see the pitfall.
   Expected: `a ['apple', 'avocado', 'apricot']`, `b ['banana', 'blueberry']`, `c ['cherry']`, then `['a', 'b', 'c', 'a']`.
6. **Lazy pipeline** — Squares of the even numbers starting from 1 (infinite), stopped as soon as a square reaches 100, using `count`, a generator expression, and `takewhile`.
   Expected: `[4, 16, 36, 64]` (100 is excluded).
7. **`accumulate`** — For `[3, 1, 4, 1, 5]` print the running sum, the running max (`accumulate(data, max)`), and the running sum starting at 100 (`initial=100`).
   Expected: `[3, 4, 8, 9, 14]`, `[3, 3, 4, 4, 5]`, `[100, 103, 104, 108, 109, 114]`.
8. **Batches and windows** — Write `batched(iterable, n)` with `islice` (yield tuples; last one may be short). Print `list(batched(range(7), 3))`. Then take `pairwise([1, 4, 9, 16])`, print it as a list, and print the list of differences `b - a`.
   Expected: `[(0, 1, 2), (3, 4, 5), (6,)]`, `[(1, 4), (4, 9), (9, 16)]`, `[3, 5, 7]`.

## Notes

- `itertools.batched` is **3.12+**; the task writes it by hand with `islice`.
- `itertools.pairwise` needs **3.10+**.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_15_generators_itertools/day15_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day15`
