# Java -> Python Quick Revision Notes

Short, day-wise notes. File details live in each day's `readme.md`.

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
- `d["a"] = 5` = `put`; `del d["a"]` = `remove`

**Handy methods**
- `d.setdefault("a", [])` — returns value, inserts default if missing
- `d.items()` / `d.keys()` / `d.values()`
- `for k, v in d.items()` = loop over `entrySet()`
- `d.update(other)` = `putAll`

**Frequency count (Java `merge`)**
- `counts[w] = counts.get(w, 0) + 1`
- or `collections.Counter(words)`

**Grouping (Java `computeIfAbsent`)**
- `groups.setdefault(key, []).append(item)`
- or `defaultdict(list)`

**Dict comprehension (Java `Collectors.toMap`)**
- `{w: len(w) for w in words}`
- with filter: `{w: len(w) for w in words if w}`

**Java watch-outs**
- Missing key with `[]` throws, it does not return null
- Don't change a dict's size while looping over it (copy: `list(d.items())`)
- Keys must be hashable: `str`, `int`, `tuple` OK; `list` not OK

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

**Dedupe**
- `list(set(items))` loses order; keep order with `list(dict.fromkeys(items))`

**Java watch-outs**
- `{}` is a dict, not a set
- Sets can't hold lists or dicts; use tuples
- Never rely on set order

---

## Day 04 — Tuples & Unpacking

**Basics (Java `Pair` / `Map.Entry`)**
- `t = (1, "a")`; immutable; `t[0]`; `len(t)`
- One-item tuple needs a comma: `(5,)`
- Hashable if contents are → usable as dict keys / set items

**Unpacking**
- `x, y = (1, 2)`; swap: `a, b = b, a`
- `first, *rest = [1, 2, 3, 4]` → `rest = [2, 3, 4]`
- `head, *_, last = items`
- Nested: `name, (x, y) = ("p", (3, 4))`
- `_` = "ignore this value"

**Loop helpers**
- `for i, v in enumerate(items, start=1)`
- `for a, b in zip(list1, list2)` — stops at the shortest
- `dict(zip(keys, values))` builds a dict
- `for k, v in d.items()` unpacks entries

**Functions returning many values**
- `return a, b` returns a tuple; caller does `x, y = f()`

**Java watch-outs**
- Tuples can't be changed: `t[0] = 1` → `TypeError`
- `zip` silently drops extra items (use `itertools.zip_longest` to keep them)
- `zip` returns an iterator; wrap in `list()` to print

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
