"""Day 09 tasks - Enums & match (Python 3.10+). Fill in each TODO, then run:
    python day_09_enums_match/day09_tasks.py
"""
from dataclasses import dataclass
from enum import Enum


# ---------- Warm-ups ----------

class Color(Enum):
    # TODO: RED = 1, GREEN = 2, BLUE = 3
    pass


def task1_basic_enum():
    # TODO: print(Color.RED, Color.RED.name, Color.RED.value)
    # Expected: Color.RED RED 1
    pass


def task2_lookup():
    # TODO: print(Color(2), Color["BLUE"]); try Color(9) except ValueError -> print "ValueError"
    # Expected: Color.GREEN Color.BLUE | ValueError
    pass


def task3_iterate():
    # TODO: print([c.name for c in Color])
    # Expected: ['RED', 'GREEN', 'BLUE']
    pass


def http_status(code):
    # TODO: match code: 200 -> "OK", 404 -> "Not Found", 500 | 503 -> "Server Error", _ -> "Unknown"
    pass


def task4_match_ints():
    # TODO: print(http_status(200), http_status(404), http_status(503), http_status(418))
    # Expected: OK Not Found Server Error Unknown
    pass


# ---------- Deeper problems ----------

class Size(Enum):
    # TODO: SMALL = ("S", 250), MEDIUM = ("M", 350), LARGE = ("L", 500)
    # TODO: def __init__(self, label, ml): store both on self
    pass


def task5_enum_fields():
    # TODO: smallest = min((s for s in Size if s.ml >= 300), key=lambda s: s.ml)
    # TODO: print(smallest, Size.MEDIUM.label, Size.LARGE.ml)
    # Expected: Size.MEDIUM M 500
    pass


class Op(Enum):
    # TODO: ADD = "+", SUB = "-", MUL = "*"
    # TODO: def apply(self, a, b): use `match self:` with dotted cases (case Op.ADD: ...)
    pass


def task6_enum_behaviour():
    # TODO: print(Op["ADD"].apply(2, 3), Op("-").apply(2, 3), Op.MUL.apply(2, 3))
    # Expected: 5 -1 6
    pass


def command(text):
    # TODO: match text.split():
    #   ["quit"] -> "bye" | ["go", d] -> f"move {d}" | ["pick", *items] -> f"pick {len(items)} items"
    #   _ -> "unknown"
    pass


def task7_sequence_patterns():
    # TODO: print command(...) for "quit", "go north", "pick key lamp", "dance", "go" (one per line)
    # Expected: bye | move north | pick 2 items | unknown | unknown
    pass


@dataclass
class Circle:
    r: float


@dataclass
class Rect:
    w: float
    h: float


def describe(shape):
    # TODO: Circle(r=0) -> "point"; Circle(r) -> f"circle {3.14159 * r * r}"
    #       Rect(w, h) if w == h -> f"square {w * h}"; Rect(w, h) -> f"rect {w * h}"; _ -> "unknown"
    pass


def task8_class_patterns():
    # TODO: print describe(...) for Circle(0), Circle(1), Rect(2, 3), Rect(4, 4), "abc"
    # Expected: point | circle 3.14159 | rect 6 | square 16 | unknown
    pass


if __name__ == "__main__":
    for task in (task1_basic_enum, task2_lookup, task3_iterate, task4_match_ints,
                 task5_enum_fields, task6_enum_behaviour, task7_sequence_patterns, task8_class_patterns):
        print(f"--- {task.__name__} ---")
        task()
