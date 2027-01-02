# Java -> Python Quick Revision Notes

Short, day-wise notes. File details live in each day's `readme.md`.

## Index

**Phase 1: Syntax, Collections & Functions**
- [Day 01 — Conditions & Loops](#day-01--conditions--loops)
- [Day 02 — Dicts & Comprehensions](#day-02--dicts--comprehensions)
- [Day 03 — Sets](#day-03--sets)
- [Day 04 — Tuples & Unpacking](#day-04--tuples--unpacking)
- [Day 05 — Functions & Arguments](#day-05--functions--arguments)
- [Day 06 — None & Null Safety](#day-06--none--null-safety)
- [Day 07 — Strings & Formatting](#day-07--strings--formatting)

**Phase 2: OOP, Data Models & Error Handling**
- [Day 08 — Dataclasses](#day-08--dataclasses)
- [Day 09 — Enums & match](#day-09--enums--match)
- [Day 10 — Protocols & ABCs](#day-10--protocols--abcs)
- [Day 11 — Inheritance & MRO](#day-11--inheritance--mro)
- [Day 12 — Exceptions](#day-12--exceptions)
- [Day 13 — Context Managers](#day-13--context-managers)
- [Day 14 — Dunder Methods](#day-14--dunder-methods)

**Phase 3: Functional Idioms, Typing & Modules**
- [Day 15 — Generator Expressions & itertools](#day-15--generator-expressions--itertools)
- [Day 16 — `yield` & Iterators](#day-16--yield--iterators)
- [Day 17 — Decorators](#day-17--decorators)
- [Day 18 — Generics & Typing](#day-18--generics--typing)
- [Day 19 — Modules & Packages](#day-19--modules--packages)
- [Day 20 — Files, pathlib, JSON & CSV](#day-20--files-pathlib-json--csv)
- [Day 21 — CLI Mini Project (argparse)](#day-21--cli-mini-project-argparse)

**Phase 4: Tooling, Testing & Concurrency Basics**
- [Day 22 — Virtual Environments & pyproject.toml](#day-22--virtual-environments--pyprojecttoml)
- [Day 23 — pytest Basics](#day-23--pytest-basics)
- [Day 24 — Logging](#day-24--logging)
- [Day 25 — Sorting & Heaps](#day-25--sorting--heaps)
- [Day 26 — Copy & Mutability](#day-26--copy--mutability)
- [Day 27 — Thread & Process Pools](#day-27--thread--process-pools)
- [Day 28 — asyncio Basics](#day-28--asyncio-basics)
- [Day 29 — Lint & Type-Check](#day-29--lint--type-check)
- [Day 30 — Final Refactor (Java → Python)](#day-30--final-refactor-java--python)

---

## Day 01 — Conditions & Loops

**Conditions**
- `:` + indentation replace `{ }`; `elif` = `else if`
- `and` / `or` / `not` = `&&` / `||` / `!`
- Range check: `200 <= status < 300`
- Ternary: `x = "OK" if status == 200 else "Error"`

**Loops**
- Only `for` and `while` (no C-style for, no do-while)
- `range(5)` → 0..4, `range(5, 10)` → 5..9, `range(0, 10, 2)` → 0,2,4,6,8
- `for item in items` — loop directly over values
- `enumerate(items)` — index + value
- Loop `else` runs only if no `break` happened

**Dict comprehension**
- `{k: v for x in items if cond}`
- Duplicate keys → later value wins

**Java watch-outs**
- `None` = Java `null`; check with `is not None`
- `"   "` (spaces only) is truthy → use `.strip()`
- `len(x)` is a function, not a method

**Examples:** `day01_condition_demo.py`, `day01_loops_demo.py`, `day01_count_word_lengths.py`

---

## Day 02 — Dicts & Comprehensions

**Basics**
- `HashMap<K,V>` = `dict`: `d = {"a": 1}`; keys are unique, insertion order is kept
- `d["a"]` raises `KeyError` if missing; `d.get("a")` returns `None`
- `getOrDefault` = `d.get("a", 0)`
- `"a" in d` = `containsKey`
- `d["a"] = 5` = `put`
- Delete: `del d["a"]` (raises if missing) or `d.pop("a")` (returns the value; `d.pop("a", None)` never raises)

**Handy methods**
- `d.setdefault("a", [])` — returns value, inserts default if missing
- `d.items()` / `d.keys()` / `d.values()`
- `for k, v in d.items()` = loop over `entrySet()`
- `d.update(other)` = `putAll`

**Frequency count (Java `merge`)**
- `counts[w] = counts.get(w, 0) + 1`
- or `collections.Counter(words)` — a dict subclass; missing key gives `0`; `.most_common()` is sorted by count

**Grouping (Java `computeIfAbsent`)**
- `groups.setdefault(key, []).append(item)`
- or `defaultdict(list)`

**Dict comprehension (Java `Collectors.toMap`)**
- `{w: len(w) for w in words}`
- with filter: `{w.strip(): len(w.strip()) for w in words if w.strip()}` — blank strings are falsy, so the `if` drops them
- Invert: `{v: k for k, v in d.items()}` (duplicate values overwrite each other)

**Sorting entries**
- `sorted(d.items(), key=lambda kv: kv[1], reverse=True)` — sort by value, descending
- `sorted` returns a new list; `key` is called once per item; the sort is stable
- Print: `for k, v in result: print(f"{k}: {v}")`

**Java watch-outs**
- Missing key with `[]` throws, it does not return null
- Don't change a dict's size while looping over it (copy: `list(d.items())`)
- Keys must be hashable: `str`, `int`, `tuple` OK; `list` not OK
- Before Python 3.12, don't reuse the same quote type inside an f-string: `f"{d['a']}"`, not `f"{d["a"]}"`

**Examples:** `day02_tasks.py` (6 tasks: basics, word frequency, group by, comprehension, sorted items, invert)

---

## Day 03 — Sets

**Basics (Java `HashSet`)**
- `s = {1, 2, 3}`; empty set is `set()` (`{}` is an empty dict!)
- `s.add(x)`, `s.discard(x)` (no error if missing), `s.remove(x)` (KeyError if missing)
- `x in s` is O(1); `len(s)`
- Unordered, unique, items must be hashable

**Set math (replaces `addAll` / `retainAll` / `removeAll`)**
- Union: `a | b` (`addAll`)
- Intersection: `a & b` (`retainAll`)
- Difference: `a - b` (`removeAll`)
- Symmetric difference: `a ^ b` (in one but not both)
- `a <= b` subset, `a >= b` superset, `a.isdisjoint(b)`
- Java mutates `a`; Python operators return a new set (use `a |= b` to mutate)

**Set comprehension**
- `{w.lower() for w in words if w}`
- Avoid calling `w.strip()` twice with the walrus: `{c for w in words if (c := w.strip().lower())}`

**Seen-set pattern (dedupe records, keep first)**
- `if key not in seen: seen.add(key); out.append(rec)` (Java: `if (seen.add(key))`)

**Reports / ranking**
- Wrap in `sorted(...)` for stable output: `sorted(today - yesterday)` (set order is never guaranteed)
- Rank pairs: `out.sort(key=lambda p: p[1], reverse=True)` (stable, ties keep input order)

**Dedupe**
- `list(set(items))` loses order; keep order with `list(dict.fromkeys(items))`

**Java watch-outs**
- `{}` is a dict, not a set
- Sets can't hold lists or dicts; use tuples
- Never rely on set order
- `{k, v}` builds a **set**, not a pair: use `(k, v)` for a tuple (order lost, and equal values collapse)
- `s.discard(x)` returns `None`; call it as a statement, don't print its result
- Don't name a variable `set`: it shadows the built-in, so `set()` breaks in that scope

**Examples:** `day03_tasks.py` (8 tasks: basics, set math, dedupe, comprehension, record dedupe, diff report, permissions, tag matcher)

---

## Day 04 — Tuples & Unpacking

**Basics (Java `Pair` / `Map.Entry`)**
- `t = (1, "a")`; immutable; `t[0]`; `len(t)`
- One-item tuple needs a comma: `(5,)` or `5,`; `(5)` is just an `int`
- The comma makes the tuple, not the parentheses: `t = 1, 2` is a tuple
- Hashable if contents are → usable as dict keys / set items

**Unpacking**
- `x, y = (1, 2)`; swap: `a, b = b, a` (right side packs a tuple, left side unpacks it)
- `first, *rest = [1, 2, 3, 4]` → `rest = [2, 3, 4]`
- `first, *middle, last = (1, 2, 3, 4, 5)` → `middle = [2, 3, 4]` (always a **list**, even from a tuple)
- `head, *_, last = items`
- Nested: `name, (x, y) = ("p", (3, 4))`; in loops: `for name, (x, y) in points`
- `_` = "ignore this value"

**`*` in a function call (unpack into arguments)**
- `zip(*pairs)` = `zip(p1, p2, ...)`: transposes rows into columns
- `letters, numbers = zip(*[("a", 1), ("b", 2)])` → `("a", "b")`, `(1, 2)`
- Not the same `*` as assignment (collects leftovers) or `def f(*args)` (collects arguments into a tuple)

**Loop helpers**
- `for i, v in enumerate(items, start=1)`: yields `(index, value)` tuples; loop over it directly (no `.items()`, that is for dicts)
- `for a, b in zip(list1, list2)` — stops at the shortest
- `zip(..., strict=True)` (3.10+) raises `ValueError` if lengths differ
- `zip_longest(a, b, fillvalue="-")` pads to the longest
- `dict(zip(keys, values))` builds a dict
- `for k, v in d.items()` unpacks entries

**Functions returning many values**
- `return a, b` returns a tuple; caller does `x, y = f()`
- Hint it as `-> tuple` or `-> tuple[int, int, float]` (not `-> dict`)

**Tuple keys (replaces a `record` key class)**
- Count: `counts[key] = counts.get(key, 0) + 1`, or `Counter(items)` in one line
- Top entry: `pair, n = max(counts.items(), key=lambda kv: kv[1])`

**Java watch-outs**
- Tuples can't be changed: `t[0] = 1` → `TypeError` (catch with `try/except TypeError as e`)
- `zip` silently drops extra items (use `itertools.zip_longest` to keep them, or `strict=True` to fail loudly)
- `zip` returns an iterator; wrap in `list()` to print
- `print(enumerate(x))` only shows `<enumerate object ...>`; use `list(enumerate(x))` to see the pairs

---

## Day 05 — Functions & Arguments

**No overloading — use defaults**
- `def greet(name, greeting="Hello")` replaces 2 overloads
- Defaults come after required params

**Keyword args**
- `greet(name="A", greeting="Hi")`; order doesn't matter
- Force keyword-only with `*`: `def f(a, *, flag=False)`
- Position-only with `/`: `def f(a, /, b)`

**Varargs (Java `T...`)**
- `def total(*nums)` → `nums` is a tuple; call `total(1, 2, 3)`
- `def f(**opts)` → `opts` is a dict; call `f(a=1, b=2)`
- Unpack on call: `total(*[1, 2, 3])`, `f(**{"a": 1})`
- Order: `def f(a, b=1, *args, key=None, **kwargs)`

**Return**
- No return statement → returns `None`
- Multiple values → tuple

**Java watch-outs**
- **Mutable default trap:** `def f(x=[])` shares ONE list across calls. Use `x=None` then `x = [] if x is None else x`
- Arguments are passed by object reference; mutating a list inside a function changes the caller's list
- Functions are objects: can be passed around and stored in dicts

---

## Day 06 — None & Null Safety

**`None` (Java `null`)**
- Check with `is None` / `is not None` (not `==`)
- `T | None` type hint replaces `Optional<T>`: `def find(id: int) -> str | None`

**Truthiness**
- Falsy: `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `False`
- Everything else is truthy (including `"   "`)
- `if items:` = "not None and not empty" for collections
- Careful: `if count:` is False when count is `0` — use `is not None` if 0 is valid

**Guard clauses (instead of nested ifs)**
- Return/raise early for bad input, keep the main logic flat:
  `if user is None: return None`

**Defaults**
- `value or "default"` — replaces `Optional.orElse` (but also replaces `0` and `""`)
- `value if value is not None else "default"` — precise version
- `d.get(key, default)` for dicts

**Walrus `:=`**
- Assign and test in one line: `if (n := len(items)) > 3: print(n)`

**Safe chaining (replaces `Optional.map`)**
- No `?.` operator: `user.address.city if user and user.address else None`

**Java watch-outs**
- No `NullPointerException`; you get `AttributeError: 'NoneType' ...` or `TypeError`
- `Objects.requireNonNull(x)` → `if x is None: raise ValueError(...)`

**Task learnings**
- Print values with `repr`: `f"{val!r}"` shows `None` / `''` / `'   '` clearly; combine with width: `f"{v!r:>6}"`
- Find first match or `None`: `next((u for u in users if u["id"] == uid), None)` (the 2nd arg of `next` is the default, replaces `findFirst().orElse(null)`)
- A bare `return` (or no return) gives `None`; write `return None` when "no result" is intentional
- No `else` needed after `return`/`raise`: guard clause, then the normal path
- Chained `.get()` calls break on a `None` in the middle: check each level (guard clauses) or walk a path in a loop
- `get_path` pattern: for each key → `if not isinstance(current, dict): return default`; `if key not in current: return default`; `current = current[key]`. Using `in` (not truthiness) keeps stored `0` / `False` / `""`
- `create_account`: check `None` first, then range (`age < 0`), or `None < 0` raises `TypeError`
- Bad value → `ValueError`; wrong type → `TypeError`
- Walrus: `if (v := d.get("key")) is not None:`; the parentheses around `:=` are required when it is part of a larger expression

---

## Day 07 — Strings & Formatting

**f-strings (Java `String.format`)**
- `f"{name} is {age}"`; expressions work: `f"{price * qty}"`
- Debug: `f"{x = }"` prints `x = 5`
- Numbers: `f"{3.14159:.2f}"` → `3.14`; `f"{1234567:,}"` → `1,234,567`; `f"{0.256:.1%}"` → `25.6%`
- Padding: `f"{'ab':>5}"` right, `<5` left, `^5` center; `f"{7:03d}"` → `007`

**Slicing `[start:stop:step]`** (replaces `substring`)
- `s[0:3]` first 3 chars; stop is excluded
- `s[-3:]` last 3; `s[::-1]` reversed
- Out-of-range slice is safe (no exception, unlike `substring`)

**Split / join (replaces `StringBuilder` loops)**
- `"a,b,c".split(",")` → list; `s.split()` splits on any whitespace
- `s.split(",", 1)` — max 1 split
- `",".join(items)` — items must be `str` → `",".join(str(x) for x in nums)`
- Build many pieces with a list + `join`, not `s += ...` in a loop

**Common methods**
- `strip()`, `lstrip()`, `rstrip()`, `lower()`, `upper()`, `title()`
- `startswith()`, `endswith()`, `in` (replaces `contains`)
- `find()` returns -1 if missing; `index()` raises `ValueError`
- `replace(old, new)` replaces all occurrences
- `partition("=")` → `(before, sep, after)`

**Java watch-outs**
- Strings are immutable (like Java) — methods return a new string
- Compare with `==` (value), not reference
- `"5" + 5` raises `TypeError` → use f-string or `str()`
- No `char` type: a char is a 1-length string; iterate with `for ch in s`

**Task learnings**
- Slice step: `s[::2]` every 2nd, `s[::-1]` reversed; step `0` raises `ValueError`; with a negative step, `start` must be greater than `stop` (`s[2:8:-1]` is `''`)
- Time from an ISO timestamp: `ts[-8:]` (from the end) or `ts[11:]` (from the front); both assume fixed widths
- `print(a, b, sep=" | ")` joins values without building an f-string
- Format spec order: `{value:<align><width>,.<precision><type>}`, e.g. `{price:>10,.2f}`; use different quote types inside `f"{'x':>5}"`
- Drop empty items: `[p for p in s.split(",") if p]` (empty string is falsy)
- Log line parser: `date, time, level, rest = line.split(" ", 3)` then `module, _, message = rest.partition(":")`; `partition` splits at the first `:` only, so the message can contain `:`
- Remove brackets/quotes by content, not position: `level.strip("[]")`, `city.strip('"')` (not `[1:6]` / `[1:5]`, which break on other lengths)
- CSV line: `cols = [c.strip() for c in line.split(",")]`, then strip whitespace first and quotes second; unpack into names (`id_, name, city, amount = ...`) to avoid index slips like `cols[3]` for `cols[2]`
- Return a `list` when a list is expected (`return a, b` gives a tuple); never return `print` instead of a value
- Table: `f"{name:<10}{qty:>5}{price:>10.2f}"`; use `''` with a width to pad an empty column: `f"{'TOTAL':<10}{'':>5}{total:>10.2f}"`; use `r['key']` for required keys (`.get()` returns `None`, which breaks `:>10.2f`)
- Palindrome: `cleaned = "".join(ch.lower() for ch in s if ch.isalnum())`, then `cleaned == cleaned[::-1]`
- Ternary: `s[:n-3] + "..." if len(s) > n else s`; the `...` counts towards `n`; `n < 3` makes `n-3` negative and gives odd results
- snake to camel: `first, *rest = s.split("_")`, then `first + "".join(w.capitalize() for w in rest)`

---

## Day 08 — Dataclasses

**Basics (Java POJO / record)**
- `@dataclass` generates `__init__`, `__repr__`, `__eq__` from annotated fields
- `==` compares field values; `is` compares identity
- Fields with defaults must come after fields without

**Options**
- `frozen=True` → immutable + hashable (like a record)
- `order=True` → `<`, `>` compare fields in declared order (`Comparable`)
- `field(default_factory=list)` for list/dict/set fields
- `field(init=False)`, `field(repr=False)` to hide a field from `__init__` / `print`

**Helpers**
- `__post_init__` runs after `__init__` → validation / derived fields
- `replace(obj, x=5)` → copy with changes (`withX`)
- `asdict(obj)` → nested dict, ready for `json.dumps`

**Java watch-outs**
- `items: list = []` raises `ValueError` — use `default_factory`
- Type hints are NOT enforced: `Point("a", "b")` works
- `eq=True` without `frozen=True` → unhashable (no set/dict-key use)
- Not immutable by default (unlike Java `record`)

**Task learnings**
- `==` compares field values (generated `__eq__`); `is` compares identity: two `Point(1, 2)` are `==` but not `is`
- `frozen=True` → assigning raises `FrozenInstanceError` (import it from `dataclasses`); catch it and print `type(e).__name__`
- Defaults go last: `role: str = "guest"` after `name: str`
- `items: list = []` raises `ValueError` when the class is defined; to test it, define the class inside `try/except ValueError`
- `field(default_factory=list)` takes the callable (`list`, not `list()`); each instance gets its own list
- `__post_init__` = Java compact constructor: validate and compute derived fields; `total: float = field(init=False)` keeps it out of the constructor
- `field(init=False)` only removes the constructor argument; the field is still in `repr` and `==` (switches: `init`, `repr`, `compare`)
- `field(compare=False)` excludes a field from `==` **and from sorting** (`order=True`): the field is ignored when comparing, so two objects that differ only in that field are equal and keep their original order when sorted. Without it, the field breaks ties (e.g. `W(1, "b")` sorts after `W(1, "a")`)
- Field names are the `repr` output: a typo like `unit_place` shows as `Order(qty=3, unit_place=2.5, ...)`, so check names against the expected output
- `order=True` compares fields in declaration order (`Comparable`); `sorted(list_of_versions)` just works
- `replace(obj, minor=5)` returns a modified copy (`withMinor`); the original is unchanged
- `frozen=True` makes it hashable, so `{Version(1, 0), Version(1, 0)}` has size 1
- `field(default="x", repr=False)` hides a field from `print` only; `asdict(p)` still includes it and recurses into nested dataclasses; `json.dumps(asdict(p))` serialises it


---

## Day 09 — Enums & match

**Enum**
- `class Color(Enum): RED = 1` → `Color.RED.name`, `.value`
- By name `Color["RED"]`, by value `Color(1)` (`ValueError` if missing)
- Iterate: `list(Color)` (Java `values()`); no `ordinal()`
- Fields: define `__init__` and use tuple values; methods work like Java enum methods

**match / case (3.10+)**
- Replaces `switch`: no fall-through, `case _:` = `default`, `case 1 | 2:` = multiple labels
- Sequence: `case ["go", d]`, `case ["pick", *rest]`
- Class: `case Circle(r)` / `case Circle(r=0)` (dataclass supports positional)
- Guard: `case Rect(w, h) if w == h:`

**Java watch-outs**
- Bare name in `case` **captures**, never compares: write `case Color.RED:` not `case RED:`
- Function as enum value becomes a method, not a member
- `StrEnum` needs 3.11+; on 3.10 use `class C(str, Enum)`
- `match` is statement-level (not an expression) — use `return` inside cases

**Task learnings**
- `print(Color.RED)` shows `Color.RED`; `.name` is `RED`, `.value` is `1`
- `Color(9)` raises `ValueError` (lookup by value); `Color["X"]` raises `KeyError` (lookup by name); catch and print `type(e).__name__`
- Tuple value + `__init__(self, label, ml)` receives the tuple unpacked; `min((s for s in Size if s.ml >= 300), key=lambda s: s.ml)` picks the smallest match
- `match self` inside an enum method needs dotted cases (`case Op.ADD:`); a bare `ADD` would capture and always match
- `Op("-")` looks up by value, `Op["ADD"]` by name
- `["pick", *items]` matches one or more elements, so `"pick"` alone gives `pick 0 items`; `["go", d]` needs exactly two, so `"go"` falls to `_`
- `case Circle(r=0)` (keyword) must come before `case Circle(r)`; first match wins
- Positional class patterns work because `@dataclass` generates `__match_args__`
- A guard (`if w == h`) is checked after the pattern matches; if it fails, matching continues with the next `case`
- A non-matching type (`"abc"`) falls through to `case _:`
- `" | ".join(...)` needs strings: `describe`/`command` must return `str` (`" | ".join([5, 3, 2])` raises `TypeError`)
- A generator expression inside `join` avoids building a temporary list


---

## Day 10 — Protocols & ABCs

**Duck typing**
- No `implements`: if the object has the method, you can call it
- Errors show up at call time (`AttributeError`), not compile time

**ABC (Java `abstract class`)**
- `class Shape(ABC)` + `@abstractmethod`; concrete methods allowed
- Abstract property: `@property` then `@abstractmethod`
- `Shape()` → `TypeError` at instantiation if any abstract method is left

**Protocol (Java `interface`, structural)**
- `class Greeter(Protocol): def greet(self) -> str: ...`
- Classes qualify by shape, no inheritance; checked only by mypy/pyright
- `@runtime_checkable` enables `isinstance(x, Greeter)`

**Which one?**
- Own the class hierarchy + shared logic → ABC
- Describe "anything with these methods" (incl. 3rd-party classes) → Protocol

**Java watch-outs**
- Nothing is enforced at class definition — only at instantiation (ABC) or by a type checker (Protocol)
- Runtime `isinstance` on a Protocol checks method names only, not signatures
- No `interface` keyword; multiple ABCs can be inherited

**Task learnings**
- Duck typing needs no shared base: `for x in (Duck(), Robot()): x.quack()`
- `Shape()` raises `TypeError` ("Can't instantiate abstract class ...") only when instantiated, not when the class is defined
- Abstract property can be satisfied by a `@property` or a plain class attribute (`name = "square"`)
- A Protocol needs no inheritance: `English` just has `greet()`. Subclassing the Protocol explicitly (`class Spanish(Greeter)`) also works, but it defeats the point of structural typing
- `isinstance(42, Closeable)` is `False`, `isinstance(Res("x"), Closeable)` is `True`; without `@runtime_checkable` it raises `TypeError`
- Template method: concrete `export_named()` in the ABC calls the abstract `export()` and reads the class attribute `name`
- Decorator pattern: `AuditedRepo(Repository)` wraps any `Repository` (logs, then delegates) and can be used wherever one is expected
- A subclass that overrides `__init__` and `save` but not `get` still raises `TypeError` on instantiation (the abstract set is not empty)
- A concrete method in the ABC (`get_or_default`) is inherited by every subclass, including the wrapper


---

## Day 11 — Inheritance & MRO

**Single inheritance (Java `extends`)**
- `class Dog(Animal):`; override by redefining — no `@Override`, every method is virtual
- `super().__init__(name)` must be called explicitly
- `isinstance(x, C)`, `issubclass(A, B)`, `type(x)` (Java `getClass()`)

**Multiple inheritance & MRO**
- `class D(B, C)`; lookup order = `D.__mro__` (C3: children first, base order kept)
- `super()` = next class in the instance's MRO, not "the parent"
- Diamond: `super()` in `B` can call `C`
- `D.__mro__` is `D, B, C, A, object`; `D().hello()` is `D B C A`
- `B().hello()` is `B A` because its instance MRO does not include `C`

**Mixins**
- Small classes adding behaviour (`JsonMixin`); list mixins first, real base last
- Use `**kwargs` + `super().__init__(**kw)` so constructors chain cooperatively
- `Product(JsonMixin, TaxMixin, Base)` has MRO `Product, JsonMixin, TaxMixin, Base, object`
- Every constructor in the cooperative chain must accept and forward unconsumed keywords
- `Named` and `Aged` can both receive the same `Person` keywords because each removes only its own argument

**Java watch-outs**
- Parent constructor is NOT auto-called
- No `final` / `private` enforcement: `_x` = convention, `__x` = name-mangled
- Prefer composition when the mixin needs lots of shared state
- Every method is virtual: overriding `pay()` or `speak()` changes dispatch on every stored subtype
- `isinstance(d, Animal)` and `issubclass(Dog, Animal)` check the inheritance relationship; `type(d) is Animal` requires exact type

**Verified Day 11 outputs**
- `Dog("Rex", "Lab").describe()` → `Rex the Lab`
- `Product("pen", 100).price_with_tax()` → `118.0`
- `Person(name="Asha", age=30)` → `Asha`, `30`
- Payroll list → `[1000, 2500, 400.0]`; total → `3900.0`

---

## Day 12 — Exceptions

**try / except (Java try / catch)**
- `try: ... except ValueError as e: ...`; multiple types: `except (A, B):`
- `else:` runs only if no exception; `finally:` always runs
- First matching `except` wins → specific before general
- `raise X("msg")`; bare `raise` inside `except` re-raises

**Custom exceptions**
- `class MyError(Exception): pass`; add fields via `__init__` + `super().__init__(msg)`
- Message: `str(e)`; chain with `raise New(...) from e` → `err.__cause__`

**Context managers (try-with-resources)**
- `with open(p) as f:` closes automatically
- Own class: `__enter__` / `__exit__` (return `True` to suppress)
- Shortcut: `@contextmanager` + `yield` inside `try/finally`

**Java watch-outs**
- No checked exceptions, no `throws`
- Never bare `except:`; catch `Exception` at most, and don't `pass` silently
- Prefer EAFP (try it, catch) over check-first
- Common mapping: `NumberFormatException` → `ValueError`, `ArithmeticException` → `ZeroDivisionError`, `NPE` → `AttributeError`/`TypeError`

**Task learnings**
- A custom exception can carry structured data such as `ValidationError.field` while its message comes from `Exception`.
- Catch child exceptions before their shared parent; `else` runs only when no exception was raised, while `finally` always runs.
- `raise ConfigError("bad port") from e` preserves the original `ValueError` in `__cause__`.
- `__exit__` can suppress an exception by returning `True`; a contextmanager's `finally` still closes resources when its body fails.
- A retry loop should make at most the requested attempts and use bare `raise` on the final failure to preserve the active exception traceback.
- The verified retry counters report `flaky` succeeded on attempt 3 and `always_fail` was called twice.


---

## Day 13 — Context Managers

**`with` (Java try-with-resources)**
- `with open("a.txt") as f:` → file closed on exit, even on exception
- Several items: `with a() as x, b() as y:` → closed in reverse order
- `ExitStack` for a dynamic number of resources

**Writing your own**
- Class: `__enter__` (value bound by `as`) and `__exit__(exc_type, exc, tb)`
- `__exit__` returns `True` → exception swallowed; `False`/`None` → re-raised
- Generator: `@contextmanager`, code before `yield` = enter, after = exit
- `contextlib.suppress(X)` replaces an empty `catch`

**Java watch-outs**
- In `@contextmanager`, wrap `yield` in `try/finally` or cleanup is skipped on error
- No `AutoCloseable` interface needed — any object with the two dunders works
- Forgetting `return False`-style intent: returning `True` by accident hides bugs

**Task learnings**
- `with open(...)` closes the file on exit; `f.closed` is `False` inside the block and `True` after it.
- `contextlib.suppress(X)` suppresses only exception `X`; statements after the raised exception in the block are skipped.
- `__exit__` receives exception details, runs during unwinding, and returning `True` suppresses the exception.
- `@contextmanager` cleanup belongs in `finally` around `yield`; multiple managers and `ExitStack` close in reverse entry order.
- Use a normal `for` loop for side-effecting `ExitStack.enter_context()` calls; an unused comprehension builds an unnecessary list.
- When temporarily redirecting `sys.stdout`, restore the original stream in `finally`.


---

## Day 14 — Dunder Methods

**Printing & identity**
- `__str__` (user-facing) vs `__repr__` (debug; shown in lists)
- `__eq__` ↔ `equals`; `__hash__` ↔ `hashCode` — define both together
- Default `==` is identity unless you define `__eq__`

**Container & callable protocols**
- `__len__`, `__getitem__` → `len(x)`, `x[i]`, slicing, `in`, iteration
- `__call__` → object used like a function; `callable(x)`
- `__bool__` → truthiness (else `__len__`, else always True)

**Operators**
- `__add__`, `__mul__`, `__radd__` (for `sum()` / `3 * v`); no operator overloading in Java
- `__lt__` + `@total_ordering` ↔ `Comparable`
- Return `NotImplemented` for unsupported operand types

**Java watch-outs**
- Only `__eq__` defined → class becomes unhashable (`__hash__ = None`)
- Equal objects must hash equal, same as Java contract
- Don't call dunders directly; use `str(x)`, `len(x)`, `x + y`


---

## Day 15 — Generator Expressions & itertools

**Generator expressions**
- `(n * n for n in it)` → lazy, single-use; `[...]` builds the full list
- Pass straight to `sum`, `max`, `any`, `all`, `"".join`
- Like a Java `Stream`: nothing runs until consumed

**itertools toolbox**
- Infinite: `count(start, step)`, `cycle`, `repeat`; cap with `islice(it, n)` / `takewhile`
- Combine: `chain`, `zip`, `product`, `combinations`, `permutations`
- Running: `accumulate(it, func, initial=)`; windows: `pairwise` (3.10+)
- `groupby(sorted(data, key=f), key=f)` ↔ `groupingBy`

**Java watch-outs**
- `groupby` groups only consecutive keys → sort first
- Each group is a lazy view; `list(grp)` before moving on
- Iterators are exhausted after one pass (Streams throw; Python silently gives empty)
- `itertools.batched` is 3.12+; write it with `islice` on older versions


---

## Day 16 — `yield` & Iterators

**Iterator protocol (Java `Iterable`/`Iterator`)**
- `__iter__` returns the iterator; `__next__` returns next item or raises `StopIteration`
- `for` loop = call `iter()` once, then `next()` until `StopIteration`
- `next(it, default)` avoids the exception

**Generators**
- Function with `yield` → returns a generator; body runs only on `next()`
- Local variables = the iterator state (no fields, no `hasNext`)
- `yield from sub` delegates to another iterable (recursion, chaining)
- `g.send(v)` pushes a value in; prime with `next(g)` first
- Infinite generators are fine; cap with `islice`

**Java watch-outs**
- Generators are single-use: second `list(g)` gives `[]`, no error
- A generator does nothing until consumed — errors inside appear late
- `return x` in a generator ends it; `x` is not delivered to a `for` loop
- Iterating a class needs `__iter__`; making it return `self` makes it one-shot


---

## Day 17 — Decorators

**Basics**
- `@d` above `def f` ≡ `f = d(f)`; a decorator is just a function taking and returning a function
- Wrapper signature: `def wrapper(*args, **kwargs)` and `return f(*args, **kwargs)`
- Always `@functools.wraps(f)` → keeps `__name__`, `__doc__`

**Variants**
- With arguments: `@retry(3)` ≡ `f = retry(3)(f)` → 3 nested functions
- Stacked: `@a` over `@b` ≡ `a(b(f))`; bottom decorator wraps first
- Registry style: store `f` in a dict and return it unchanged
- Built-ins: `functools.lru_cache`, `staticmethod`, `property`

**Java watch-outs**
- Not annotations: the decorator code runs at definition time, no framework or proxy
- Forgetting `return` in the wrapper → every call returns `None`
- `@retry` without parentheses passes the function as `times`
- State lives in closures (`cache = {}` in the outer function), not in fields


---

## Day 18 — Generics & Typing

**Built-in generics**
- `list[str]`, `dict[str, int]`, `tuple[int, ...]` (3.9+); `X | None` (3.10+)
- Hints are NOT enforced at runtime — checked by `mypy` / `pyright` / IDE

**TypeVar & Generic**
- `T = TypeVar("T")`; `def first(xs: list[T]) -> T`
- `class Box(Generic[T])` ≈ `class Box<T>`
- `TypeVar("T", bound=X)` ≈ `<T extends X>`
- 3.12+: `def first[T](xs: list[T]) -> T`, `class Box[T]:`

**Callable & Optional**
- `Callable[[int, str], bool]` ≈ `BiFunction<Integer,String,Boolean>`
- `Optional[T]` = `T | None` — a plain nullable, not a wrapper object
- `Protocol` = structural interface (no `implements` needed)

**Java watch-outs**
- No runtime type checks: `Box[int]("x")` runs fine
- No wildcards (`? extends`); use `Sequence[T]` / `Iterable[T]` for read-only params
- Prefer `Iterable`/`Sequence` in params, concrete `list` in returns


---

## Day 19 — Modules & Packages

**Module = file, package = folder**
- `utils.py` → `import utils`; folder + `__init__.py` → package
- `__init__.py` runs on first import; use it to re-export: `from .models import Product`
- Any number of classes/functions per file (no one-public-class rule)

**Imports**
- Absolute: `from shop.models import Product`
- Relative (inside package): `from .models import Product`, `from ..x import y`
- `import x as y` alias; `from x import *` honours `__all__`
- Search path is `sys.path` (script's folder first) ≈ classpath

**Entry points**
- `if __name__ == "__main__":` ≈ `public static void main`
- `python -m shop` runs `shop/__main__.py`

**Java watch-outs**
- No `public`/`private`: `_name` is convention, `__all__` only affects `import *`
- Circular imports break at import time — extract a third module
- Don't name a file `math.py`/`json.py` (shadows stdlib)
- Relative imports fail when the file is run directly — use `python -m pkg.mod`


---

## Day 20 — Files, pathlib, JSON & CSV

**pathlib**
- `Path("a") / "b.txt"` builds paths; `.name`, `.stem`, `.suffix`, `.parent`
- `p.exists()`, `p.is_dir()`, `p.mkdir(parents=True, exist_ok=True)`
- `p.glob("*.txt")` / `p.rglob(...)` (recursive); wrap in `sorted()`

**Read / write**
- `p.read_text(encoding="utf-8")`, `p.write_text(s, encoding="utf-8")`
- `with open(p) as f:` closes automatically (≈ try-with-resources)
- Always give `encoding="utf-8"`

**json / csv / toml**
- `json.loads/dumps` (strings), `json.load/dump` (file objects)
- `csv.DictReader` / `DictWriter`; open with `newline=""`; values are all `str`
- `tomllib` is 3.11+ and read-only (`load` needs binary mode); on 3.10 use `tomli`

**Java watch-outs**
- `Path` is not a `str` — convert with `str(p)` / `as_posix()`
- Forgetting `encoding` breaks on Windows
- CSV numbers come back as strings — cast yourself
- `glob` order is not guaranteed


---

## Day 21 — CLI Mini Project (argparse)

**Entry point**
- `def main(argv=None) -> int` + `if __name__ == "__main__": sys.exit(main())`
- `sys.argv[1:]` ≈ `args`; pass a list to `parse_args(argv)` to test

**argparse**
- Positional: `add_argument("name")`; option: `add_argument("--greeting", default="Hello")`
- Flag: `action="store_true"`; typed: `type=int`; allowed values: `choices=[...]`
- `nargs="+"` list, `action="append"` repeatable, `add_subparsers(dest="cmd")` git-style
- `--dry-run` → `ns.dry_run`; `-h` is automatic

**Exit codes**
- `0` success, non-zero failure; argparse bad input → `SystemExit(2)`
- Errors go to `print(..., file=sys.stderr)`

**Java watch-outs**
- Every CLI value is a `str` unless `type=` is set
- Don't call `sys.exit` inside logic — return a code from `main`
- Keep logic in pure functions; parsing only in `main`


---

## Day 22 — Virtual Environments & pyproject.toml

**Virtual environment**
- One `.venv/` per project (not a shared `~/.m2`); never install into system Python
- `python -m venv .venv` → `.venv\Scripts\Activate.ps1` → `deactivate`
- Inside a venv: `sys.prefix != sys.base_prefix`
- `uv` = fast venv + pip + lock: `uv add x`, `uv sync`, `uv run python app.py`

**pyproject.toml (≈ pom.xml)**
- `[build-system]`, `[project]` (`name`, `version`, `requires-python`, `dependencies`)
- `[project.optional-dependencies] dev = [...]` ≈ test scope
- `[project.scripts] tool = "pkg.mod:main"` ≈ Main-Class
- `python -m pip install -e ".[dev]"` = editable install

**Pinning**
- `==1.2.3` exact, `>=1.2,<2` range, `~=1.2` compatible
- `pip freeze > requirements.txt` or `uv.lock` = reproducible build
- Apps pin exactly; libraries use ranges

**Java watch-outs**
- Forgetting to activate → packages go to the global Python
- Use `python -m pip`, not bare `pip`
- Commit `pyproject.toml` + lock file; ignore `.venv/`


---

## Day 23 — pytest Basics

**Writing tests**
- File `test_*.py`, function `test_*`; no class needed
- Plain `assert x == y` (rich diff on failure); no `assertEquals`
- `pytest.raises(ValueError, match="regex")` = `assertThrows`
- Floats: `assert a == pytest.approx(0.3)`

**Fixtures**
- `@pytest.fixture` = `@BeforeEach`; injected by parameter name
- Fixtures can use other fixtures; new instance per test by default
- Built-ins: `tmp_path` (temp dir), `monkeypatch`, `capsys`

**Parametrize**
- `@pytest.mark.parametrize("a, b", [(1, 2), (3, 4)])` = `@ParameterizedTest`
- `pytest.param(..., id="name")` for readable test ids

**Run**
- `pytest -v`, `pytest -k word`, `pytest -x` (stop at first failure)

**Java watch-outs**
- Name must start with `test_` or the test silently never runs
- Don't compare floats with `==`
- Fixtures are matched by parameter NAME, not annotation


---

## Day 24 — Logging

**Loggers**
- `log = logging.getLogger(__name__)` at top of every module
- Levels: `DEBUG < INFO < WARNING < ERROR < CRITICAL`; default threshold is `WARNING`
- Dotted names form a hierarchy; records propagate to parent handlers

**Handlers & formatters**
- Handler = Appender (`StreamHandler`, `FileHandler`); each has its own level
- `Formatter("%(asctime)s %(name)s %(levelname)s %(message)s")`
- Quick setup: `logging.basicConfig(level=logging.INFO, format=...)`
- Big setups: `logging.config.dictConfig({...})`

**Using it**
- `log.info("user=%s", u)` — pass args, not f-strings
- `log.exception("msg")` inside `except` adds the traceback
- Context (MDC): `LoggerAdapter(log, {"req": id})` or a `Filter`

**Java watch-outs**
- `info` prints nothing by default (root level is WARNING)
- `basicConfig` is ignored if the root logger already has handlers
- Re-adding a handler on each call duplicates output
- Libraries log; only the application configures handlers


---

## Day 25 — Sorting & Heaps

**Sorting**
- `sorted(it)` → new list; `lst.sort()` → in place, returns `None`
- `key=` function replaces `Comparator`; `reverse=True` for descending
- Multi-key: key returns a tuple `(e.dept, -e.salary)`
- Sort is stable (equal keys keep order)
- `operator.attrgetter("age")` / `itemgetter(1)` instead of lambdas

**heapq (min-heap on a list)**
- `heappush(h, x)`, `heappop(h)`, `h[0]` = peek, `heapify(lst)`
- Max-heap: push negatives
- Objects/ties: push `(priority, counter, obj)`
- `nlargest(n, it, key=)`, `nsmallest(n, it, key=)`, `merge(*sorted_iterables)`

**Java watch-outs**
- `x = lst.sort()` gives `None`
- No two-argument comparator; use `key` (or `functools.cmp_to_key` as last resort)
- A heap list is not fully sorted, only `h[0]` is guaranteed smallest
- Mixed types (`int` vs `str`) can't be sorted: `TypeError`


---

## Day 26 — Copy & Mutability

**References**
- `b = a` never copies; both names point to the same object
- `==` compares values, `is` compares identity
- Mutable: `list`, `dict`, `set`, most objects; immutable: `int`, `str`, `tuple`, `frozenset`

**Copying**
- Shallow: `a.copy()`, `list(a)`, `a[:]`, `copy.copy(a)` — inner objects still shared
- Deep: `copy.deepcopy(a)` — recursive; handles cycles and shared refs
- Immutable "copy" of objects: `dataclasses.replace(obj, x=1)` on a frozen dataclass

**Shared-state bugs**
- `[[0] * 3] * 3` → 3 names for one row; use `[[0] * 3 for _ in range(3)]`
- Class attribute `tags = []` is shared; create in `__init__`
- Mutable default args (Day 05)
- Functions that mutate arguments: return a new object instead

**Java watch-outs**
- Java primitives are copied on assignment; in Python every name is a reference (ints are just immutable)
- `new ArrayList<>(a)` is shallow, same as `a.copy()`
- `t[0] += [5]` on a tuple mutates the inner list AND raises `TypeError`


---

## Day 27 — Thread & Process Pools

**`concurrent.futures` (Java `ExecutorService`)**
- `with ThreadPoolExecutor(max_workers=4) as ex:` → auto shutdown + wait on exit
- `ex.submit(fn, *args)` → `Future`; `.result()` blocks (like `Future.get()`)
- `ex.map(fn, items)` → results in input order (like `invokeAll`)
- `as_completed(futures)` → yields in finish order (like `CompletionService`)

**Threads vs processes**
- Threads → I/O-bound (network, files, sleep); GIL is released while waiting
- Processes → CPU-bound; each has its own interpreter + GIL
- Process args/results are pickled → use top-level functions, keep data small
- Windows: `if __name__ == "__main__":` guard is mandatory for `ProcessPoolExecutor`

**Errors & timeouts**
- Exception in worker is re-raised by `.result()` (no `ExecutionException` wrapper)
- `.result(timeout=1)` → `concurrent.futures.TimeoutError`
- `.cancel()` works only on not-yet-started tasks; `.exception()` returns it without raising

**Java watch-outs**
- No `shutdown()` call needed if you use `with`
- Worker threads share memory → still need `threading.Lock` for shared counters
- `map` raises the first failure only when you iterate to that item
- Lambdas/closures can't be pickled → can't go to a process pool


---

## Day 28 — asyncio Basics

**Coroutines (Java `CompletableFuture`)**
- `async def f()` → calling it returns a coroutine; nothing runs yet
- `await f()` runs it and gives the result; only allowed inside `async def`
- Entry point: `asyncio.run(main())` (once, at the top)
- Single thread, cooperative: tasks switch only at `await`

**Concurrency tools**
- `asyncio.gather(a(), b())` → run together, results in input order (like `allOf`)
- `asyncio.create_task(c)` → schedule now, `await` it later
- `asyncio.wait_for(c, timeout=1)` → `asyncio.TimeoutError` (like `orTimeout`)
- `gather(..., return_exceptions=True)` → errors come back as values
- `asyncio.Semaphore(n)`, `asyncio.Queue()` → limit concurrency / producer-consumer
- 3.11+: `async with asyncio.TaskGroup() as tg:` and `asyncio.timeout(1)`

**Use it for**
- Many slow I/O calls (HTTP, DB) with one thread
- Not for CPU work; blocking calls (`time.sleep`, `requests`) freeze everything

**Java watch-outs**
- Forgetting `await` → you get a coroutine object, not the value (and a "never awaited" warning)
- `time.sleep()` blocks the loop; use `await asyncio.sleep()` or `await asyncio.to_thread(fn)`
- `create_task` result must be kept/awaited or it may be garbage-collected
- Don't call `asyncio.run` inside a running loop (e.g. Jupyter) → use `await`


---

## Day 29 — Lint & Type-Check

**Tools**
- `pip install ruff mypy`
- `ruff check` → lint (Checkstyle/PMD); `ruff check --fix` → safe auto-fixes
- `ruff format` → formatter (google-java-format); `--check` / `--diff` to preview
- `mypy file.py` → static types (the compiler you don't get by default); `--strict` for all-annotated code

**Common ruff codes**
- `F401` unused import, `F841` unused variable
- `E711` `== None` → `is None`; `E712` `== True`
- `E722` bare `except:`; `E401` several imports on one line
- Pass `--select E,F` for stable output (default rules change by version)

**mypy messages**
- `Incompatible types in assignment`
- `Argument 1 to "f" has incompatible type "str"; expected "int"`
- `Missing return statement`
- `Function is missing a type annotation` (strict only)

**Config**
- `pyproject.toml` → `[tool.ruff]`, `[tool.ruff.lint] select = [...]`, `[tool.mypy] strict = true`
- Silence one line: `# noqa: F401` (ruff), `# type: ignore[code]` (mypy)

**Java watch-outs**
- Type hints are NOT enforced at runtime; only mypy/IDE checks them
- mypy is opt-in: green tests ≠ type-correct code
- `X | None` is the `Optional<X>`; mypy makes you check before use
- Run lint + format + mypy before every commit (or in CI)


---

## Day 30 — Final Refactor (Java → Python)

**Porting checklist**
- `class` + getters/ctor → `@dataclass(frozen=True)` (Java `record`)
- `enum` → `class X(Enum)`; `X.valueOf("A")` → `X["A"]`
- `extends RuntimeException` → `class FooError(Exception)`
- `Optional<T>` → `T | None`; `OptionalDouble` → `float | None`
- `size()` → `__len__`; `toString()` → dataclass auto `__repr__`

**Streams → comprehensions**
- `stream().filter().map().toList()` → `[f(x) for x in xs if cond(x)]`
- `mapToDouble(..).sum()` → `sum(o.amount for o in orders)`
- `findFirst()` → `next((o for o in orders if ...), None)`
- `groupingBy` → `defaultdict(list)` or loop; `counting()` → `Counter`
- `sorted(Comparator...).limit(n)` → `sorted(xs, key=..., reverse=True)[:n]`
- `TreeMap` → `dict(sorted(d.items()))`

**Quality gate**
- `pytest -v` → behaviour; `ruff check` + `ruff format` → style; `mypy --strict` → types
- Write the test first, then port one method at a time

**Java watch-outs**
- `HashMap` order is random; Python dicts keep insertion order
- No `private`: `_name` is only a convention
- Float sums can differ in the last digits; compare with `pytest.approx`
- Don't translate line by line — drop getters, builders, null checks, boilerplate

