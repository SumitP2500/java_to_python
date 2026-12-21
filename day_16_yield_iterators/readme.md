# Day 16 — `yield` & Iterators

## Goal
Write generator functions with `yield` and understand the iterator protocol (`__iter__`/`__next__`) as Python's version of Java's `Iterable`/`Iterator`.

## Files

| File | Purpose |
| :--- | :--- |
| `day16_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `Iterable<T>.iterator()` | `__iter__` (returns an iterator) |
| `Iterator.hasNext()` / `next()` | `__next__` (raises `StopIteration` when finished) |
| hand-written `Iterator` class with state fields | function with `yield` (state lives in local variables) |
| `for (T x : iterable)` | `for x in iterable:` |
| `Stream.generate(supplier)` / `iterate` | infinite generator, cap with `islice` |
| recursive flatten with a list accumulator | `yield from` |
| no equivalent | `gen.send(value)` (two-way generator) |

Rules: a function containing `yield` returns a generator object and runs NO code until `next()`; each `yield` pauses and keeps local state; generators are single-use; `next(it, default)` avoids `StopIteration`; `yield from sub` delegates to a sub-iterator; for `send()`, call `next(g)` once first to run to the first `yield`.
**Pitfall:** `return value` inside a generator does not return a value to the caller — it just ends iteration.

## Java vs Python Snippets

**Iterator class -> generator function (tasks 1, 4)**
```java
class Countdown implements Iterable<Integer> {
    private final int start;
    Countdown(int start) { this.start = start; }
    public Iterator<Integer> iterator() {
        return new Iterator<>() {
            int n = start;
            public boolean hasNext() { return n > 0; }
            public Integer next() { return n--; }
        };
    }
}
```
```python
def countdown(n):                 # generator: ~10 lines of Java become 3
    while n > 0:
        yield n
        n -= 1

class Countdown:                  # the explicit protocol (task 4)
    def __init__(self, n): self.n = n
    def __iter__(self): return self
    def __next__(self):
        if self.n <= 0:
            raise StopIteration
        self.n -= 1
        return self.n + 1
```

**Single-use + manual `next` (tasks 2, 3)**
```java
Iterator<String> it = List.of("a", "b").iterator();
it.next(); it.next();
if (!it.hasNext()) System.out.println("done");   // NoSuchElementException if you call next() anyway
```
```python
g = (x for x in ["a", "b"])
next(g); next(g)
next(g, "done")                   # 'done' (default instead of exception)
list(g)                           # [] -> already exhausted
```

**Infinite sequence (task 5)**
```java
IntStream.iterate(0, i -> i + 1).limit(10);   // stateless; Fibonacci needs a pair state:
Stream.iterate(new long[]{0, 1}, f -> new long[]{f[1], f[0] + f[1]})
      .limit(10).map(f -> f[0]).toList();     // [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```
```python
def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

list(islice(fib(), 10))           # from itertools import islice
```

**Recursion -> `yield from` (task 6)**
```java
static void flatten(List<?> in, List<Object> out) {
    for (Object o : in) {
        if (o instanceof List<?> sub) flatten(sub, out);
        else out.add(o);
    }
}
```
```python
def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)     # delegate to the sub-generator
        else:
            yield item
```

**Two-way generator, no Java equivalent (task 7)**
```python
def running_avg():
    total, count, avg = 0, 0, None
    while True:
        value = yield avg          # yield sends avg out, receives next value in
        total += value
        count += 1
        avg = total / count

g = running_avg()
next(g)                            # prime: run to the first yield
g.send(10)                         # 10.0
```

**Lazy pipeline (task 8)**
```java
lines.stream().filter(l -> l.startsWith("ERROR"))
     .map(l -> l.split(" ")[1].toUpperCase())
     .findFirst();                 // streams are lazy and pull one element at a time
```
```python
errors = (l for l in lines if l.startswith("ERROR"))
names = (l.split()[1].upper() for l in errors)
next(names)                        # pulls only as many lines as needed
```

## Tasks

1. **Basic generator** — `countdown(n)` yields `n` down to `1`. Print `list(countdown(3))`.
   Expected: `[3, 2, 1]`.
2. **Single use** — `g = countdown(3)`; print `list(g)` and `list(g)` on the same line.
   Expected: `[3, 2, 1] []`.
3. **Manual `next`** — Generator `ab()` yields `"a"`, then `"b"`. Print `next(g)`, `next(g)`, `next(g, "done")` on one line. Then call `next(g)` inside `try/except StopIteration` and print `StopIteration`.
   Expected: `a b done`, `StopIteration`.
4. **Iterator class** — `class Countdown` with `__init__(n)`, `__iter__` (returns `self`), `__next__` (raise `StopIteration` at 0). Print `list(Countdown(3))`.
   Expected: `[3, 2, 1]`.
5. **Infinite Fibonacci** — `fib()` yields forever starting `0, 1`. Print the first 10 using `islice`.
   Expected: `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]`.
6. **`yield from`** — `flatten(items)` recursively flattens nested lists. Print `list(flatten([1, [2, [3, 4]], 5]))`.
   Expected: `[1, 2, 3, 4, 5]`.
7. **`send()`** — `running_avg()` as shown above. Prime it with `next(g)`, then print `g.send(10)`, `g.send(20)`, `g.send(60)` on one line.
   Expected: `10.0 15.0 30.0`.
8. **Lazy pipeline with trace** — `source(lines)` prints `read <line>` then yields each line; `errors(it)` yields only lines starting with `ERROR`; `shout(it)` yields the second word upper-cased. Chain `shout(errors(source(["INFO start", "ERROR disk", "INFO ok", "ERROR net"])))` into `p`. Print `first: ` plus `next(p)`, then print `rest: ` plus `list(p)`.
   Expected:
   `read INFO start`, `read ERROR disk`, `first: DISK`, `read INFO ok`, `read ERROR net`, `rest: ['NET']`
   (items flow one at a time through all stages; nothing is read ahead).

## Notes

- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_16_yield_iterators/day16_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day16`
