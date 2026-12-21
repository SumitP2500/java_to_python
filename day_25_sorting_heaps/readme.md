# Day 25 — Sorting & Heaps

## Goal
Replace `Comparator`, `Collections.sort`, and `PriorityQueue` with `sorted`/`key`, `operator` helpers, and `heapq`.

## Files

| File | Purpose |
| :--- | :--- |
| `day25_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `Collections.sort(list)` / `list.sort(null)` | `list.sort()` (in place, returns `None`) |
| `stream.sorted()` (new list) | `sorted(iterable)` |
| `Comparator.comparing(P::age)` | `key=attrgetter("age")` / `key=lambda p: p.age` |
| `.thenComparing(...)` | key returns a tuple: `key=lambda e: (e.dept, e.name)` |
| `.reversed()` | `reverse=True` (or negate numbers in the key) |
| `PriorityQueue<T>` (min-heap) | `heapq` functions on a plain `list` |
| `new PriorityQueue<>(Comparator.reverseOrder())` | push negated values or `(-priority, ...)` |
| top-N via stream `limit(n)` | `heapq.nlargest(n, it, key=...)` |

Rules: you sort with a `key` function (computed once per item), not a two-argument comparator; sorting is **stable** (equal keys keep original order); `sorted()` returns a new list, `list.sort()` mutates and returns `None`; `heap[0]` is the smallest item, but the list is only heap-ordered, not fully sorted.
**Pitfalls:** `x = nums.sort()` makes `x` `None`; heap items must be comparable — for objects use `(priority, counter, obj)` tuples so ties never compare the objects; `heapq` is min-heap only; strings sort by code point (`"B" < "a"`), use `key=str.lower` for case-insensitive.

## Java vs Python Snippets

**sort / sorted (tasks 1, 2)**
```java
List<Integer> nums = new ArrayList<>(List.of(5, 2, 9, 1));
List<Integer> copy = nums.stream().sorted().toList();   // new list
nums.sort(Comparator.reverseOrder());                   // in place
words.sort(Comparator.comparingInt(String::length));
```
```python
nums = [5, 2, 9, 1]
copy = sorted(nums)                  # new list
nums.sort(reverse=True)              # in place, returns None
words.sort(key=len)
```

**Comparator.comparing (tasks 3, 5)**
```java
people.sort(Comparator.comparingInt(Person::age));
emps.sort(Comparator.comparing(Emp::dept)
        .thenComparing(Emp::salary, Comparator.reverseOrder()));
```
```python
people.sort(key=attrgetter("age"))
emps.sort(key=lambda e: (e.dept, -e.salary))   # dept asc, salary desc
```

**PriorityQueue (tasks 4, 7)**
```java
PriorityQueue<Integer> pq = new PriorityQueue<>();
pq.add(5); pq.add(1); pq.add(8);
pq.peek();   // 1
pq.poll();   // 1
PriorityQueue<Integer> max = new PriorityQueue<>(Comparator.reverseOrder());
```
```python
heap = []
heapq.heappush(heap, 5); heapq.heappush(heap, 1); heapq.heappush(heap, 8)
heap[0]                 # 1  (peek)
heapq.heappop(heap)     # 1  (poll)
max_heap = []
heapq.heappush(max_heap, -5)   # store negatives; negate again on pop
```

**Top-N (tasks 6, 8)**
```java
List<Integer> top2 = nums.stream().sorted(Comparator.reverseOrder()).limit(2).toList();
```
```python
top2 = heapq.nlargest(2, nums)
cheapest = heapq.nsmallest(3, items, key=attrgetter("price"))
```

## Tasks

1. **sorted vs sort** — `nums = [5, 2, 9, 1]`; print `sorted(nums)`, `sorted(nums, reverse=True)`, then `result = nums.sort()` and print `result, nums`.
   Expected: `[1, 2, 5, 9]`, `[9, 5, 2, 1]`, `None [1, 2, 5, 9]`.
2. **key=len** — sort `["pear", "fig", "banana", "kiwi"]` by length.
   Expected: `['fig', 'pear', 'kiwi', 'banana']`.
3. **attrgetter** — `Person("Asha", 31)`, `Person("Ben", 25)`, `Person("Chen", 28)` sorted by age; print names.
   Expected: `['Ben', 'Chen', 'Asha']`.
4. **heap basics** — push `5, 1, 8, 3`; print `heap[0]`, then pop all.
   Expected: `1` and `[1, 3, 5, 8]`.
5. **Multi-key sort** — emps `A eng 100`, `B hr 80`, `C eng 120`, `D hr 90`, `E eng 100`; sort by dept asc, salary desc; print names.
   Expected: `['C', 'A', 'E', 'D', 'B']` (A stays before E).
6. **nlargest / nsmallest** — `Counter("the cat and the dog and the bird".split())` top 2 by count; `nsmallest(3, [7, 2, 9, 4, 1])`; names of the 2 highest-paid emps from task 5.
   Expected: `[('the', 3), ('and', 2)]`, `[1, 2, 4]`, `['C', 'A']`.
7. **Priority queue with tie-break** — push `(priority, counter, name)` for `(2,write) (1,plan) (2,test) (3,ship) (1,design)`; pop all names. Then a max-heap of `4, 9, 1` using negation.
   Expected: `['plan', 'design', 'write', 'test', 'ship']` and `[9, 4, 1]`.
8. **Top-k stream + merge** — keep a size-3 min-heap over `[5, 1, 9, 3, 7, 8, 2]`; after each item once it holds 3, record `heap[0]`. Then `heapq.merge` three sorted lists `[1,4,7] [2,5,8] [3,6,9]`.
   Expected: `[1, 3, 5, 7, 7]`, final heap descending `[9, 8, 7]`, merge `[1, 2, 3, 4, 5, 6, 7, 8, 9]`.

## Notes

- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_25_sorting_heaps/day25_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day25`
