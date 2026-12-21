# Day 09 — Enums & match

## Goal
Replace Java `enum` and `switch` with Python `Enum` and structural pattern matching (`match`/`case`, Python 3.10+).

## Files

| File | Purpose |
| :--- | :--- |
| `day09_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `enum Color { RED, GREEN }` | `class Color(Enum): RED = 1; GREEN = 2` |
| `c.name()` / `c.ordinal()` | `c.name` / (no ordinal — use `c.value`) |
| `Color.valueOf("RED")` | `Color["RED"]` |
| lookup by value | `Color(1)` (raises `ValueError` if missing) |
| `Color.values()` | `list(Color)` |
| enum constructor + fields | `__init__` on the Enum, value is a tuple |
| enum method | normal method on the class |
| `switch` (expression, patterns) | `match` / `case` |
| `default ->` | `case _:` |
| `case 1, 2 ->` | `case 1 \| 2:` |

Rules: `match` needs Python 3.10+; no fall-through, first matching `case` wins; a bare name in a pattern **captures** (binds) — it does not compare; compare against constants with a dotted name (`Color.RED`) or a literal.
**Capture trap:** `case RED:` matches anything and assigns it to `RED` — always write `case Color.RED:`.
**Function-value trap:** a function assigned as an enum value becomes a method, not a member — use a tuple/str value and `match self` instead.
`StrEnum` (value is a str, `str(c)` is the value) needs Python 3.11+; on 3.10 use `class C(str, Enum)`.

## Java vs Python Snippets

**Basic enum, lookup (tasks 1, 2, 3)**
```java
enum Color { RED, GREEN, BLUE }
Color c = Color.RED;
System.out.println(c + " " + c.name() + " " + c.ordinal());   // RED RED 0
Color g = Color.valueOf("GREEN");
for (Color x : Color.values()) System.out.println(x.name());
```
```python
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

c = Color.RED
print(c, c.name, c.value)        # Color.RED RED 1
g = Color["GREEN"]               # by name
h = Color(2)                     # by value
for x in Color:
    print(x.name)
```

**switch -> match (task 4)**
```java
static String http(int code) {
    return switch (code) {
        case 200 -> "OK";
        case 404 -> "Not Found";
        case 500, 503 -> "Server Error";
        default -> "Unknown";
    };
}
```
```python
def http(code):
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500 | 503:
            return "Server Error"
        case _:
            return "Unknown"
```

**Enum with fields (task 5)**
```java
enum Size {
    SMALL("S", 250), MEDIUM("M", 350), LARGE("L", 500);
    final String label; final int ml;
    Size(String label, int ml) { this.label = label; this.ml = ml; }
}
```
```python
class Size(Enum):
    SMALL = ("S", 250)
    MEDIUM = ("M", 350)
    LARGE = ("L", 500)

    def __init__(self, label, ml):       # receives the tuple unpacked
        self.label = label
        self.ml = ml

Size.MEDIUM.ml     # 350
```

**Enum with behaviour (task 6)**
```java
enum Op {
    ADD { int apply(int a, int b) { return a + b; } },
    SUB { int apply(int a, int b) { return a - b; } };
    abstract int apply(int a, int b);
}
```
```python
class Op(Enum):
    ADD = "+"
    SUB = "-"

    def apply(self, a, b):
        match self:
            case Op.ADD:         # dotted name = compare, not capture
                return a + b
            case Op.SUB:
                return a - b
```

**Sequence patterns (task 7)** — no direct Java equivalent
```python
match line.split():
    case ["quit"]:                 # exactly one element
        ...
    case ["go", direction]:        # exactly two; binds `direction`
        ...
    case ["pick", *items]:         # one or more; *items is a list
        ...
    case _:
        ...
```

**Class patterns + guards (task 8)**
```java
// Java 21 record patterns
static String d(Object s) {
    return switch (s) {
        case Circle(double r) when r == 0 -> "point";
        case Circle(double r) -> "circle " + (3.14159 * r * r);
        case Rect(double w, double h) when w == h -> "square " + (w * h);
        case Rect(double w, double h) -> "rect " + (w * h);
        default -> "unknown";
    };
}
```
```python
match s:
    case Circle(r=0):                          # keyword pattern: attribute == 0
        ...
    case Circle(r):                            # positional: uses __match_args__ (dataclass sets it)
        ...
    case Rect(w, h) if w == h:                 # guard
        ...
    case _:
        ...
```

## Tasks

1. **Basic enum** — `Color` with `RED=1, GREEN=2, BLUE=3`. Print `Color.RED`, `Color.RED.name`, `Color.RED.value` on one line.
   Expected: `Color.RED RED 1`.
2. **Lookup** — Print `Color(2)` and `Color["BLUE"]` on one line. Then catch the error for `Color(9)` and print `ValueError`.
   Expected: `Color.GREEN Color.BLUE`, then `ValueError`.
3. **Iterate** — Print `[c.name for c in Color]`.
   Expected: `['RED', 'GREEN', 'BLUE']`.
4. **match on ints** — `http_status(code)`: 200 → `OK`, 404 → `Not Found`, 500 or 503 → `Server Error`, else `Unknown`. Print for 200, 404, 503, 418 on one line.
   Expected: `OK Not Found Server Error Unknown`.
5. **Enum with fields** — `Size` with `SMALL=("S",250)`, `MEDIUM=("M",350)`, `LARGE=("L",500)` and `__init__(label, ml)`. Find the smallest size with `ml >= 300` (use `min(..., key=...)`); print it, `Size.MEDIUM.label`, `Size.LARGE.ml`.
   Expected: `Size.MEDIUM M 500`.
6. **Enum with behaviour** — `Op` (`ADD="+"`, `SUB="-"`, `MUL="*"`) with `apply(a, b)` using `match self`. Print `Op["ADD"].apply(2, 3)`, `Op("-").apply(2, 3)`, `Op.MUL.apply(2, 3)` on one line.
   Expected: `5 -1 6`.
7. **Sequence patterns** — `command(text)` on `text.split()`: `["quit"]` → `bye`; `["go", d]` → `move <d>`; `["pick", *items]` → `pick <n> items`; anything else → `unknown`. Print for `"quit"`, `"go north"`, `"pick key lamp"`, `"dance"`, `"go"` (one per line).
   Expected: `bye`, `move north`, `pick 2 items`, `unknown`, `unknown`.
8. **Class patterns + guard** — dataclasses `Circle(r)` and `Rect(w, h)`. `describe(shape)`: `Circle(r=0)` → `point`; circle → `circle <3.14159*r*r>`; `Rect` with `w == h` → `square <w*h>`; other `Rect` → `rect <w*h>`; anything else → `unknown`. Print for `Circle(0)`, `Circle(1)`, `Rect(2,3)`, `Rect(4,4)`, `"abc"` (one per line).
   Expected: `point`, `circle 3.14159`, `rect 6`, `square 16`, `unknown`.

## Notes

- `match`/`case` needs **Python 3.10+**.
- `StrEnum` is **3.11+**. On 3.10 use `class Color(str, Enum)` instead.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_09_enums_match/day09_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day09`
