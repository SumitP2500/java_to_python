"""Day 09 tasks - Enums & match (Python 3.10+). Fill in each TODO, then run:
    python day_09_enums_match/day09_tasks.py
"""
from dataclasses import dataclass
from enum import Enum


# ---------- Warm-ups ----------

class Color(Enum):
    # RED = 1, GREEN = 2, BLUE = 3
    RED = 1
    GREEN = 2
    BLUE = 3


def task1_basic_enum():
    # print(Color.RED, Color.RED.name, Color.RED.value)
    print(Color.RED, Color.RED.name, Color.RED.value)
    # Expected: Color.RED RED 1


def task2_lookup():
    # print(Color(2), Color["BLUE"]); try Color(9) except ValueError -> print "ValueError"
    print(Color(2), Color["BLUE"])
    try:
        Color(9)
    except ValueError as e:
        print(type(e).__name__)
    # Expected: Color.GREEN Color.BLUE | ValueError


def task3_iterate():
    # print([c.name for c in Color])
    print([c.name for c in Color])
    # Expected: ['RED', 'GREEN', 'BLUE']


def http_status(code):
    # match code: 200 -> "OK", 404 -> "Not Found", 500 | 503 -> "Server Error", _ -> "Unknown"
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500 | 503:
            return "Server Error"
        case _:
            return "Unknown"


def task4_match_ints():
    # print(http_status(200), http_status(404), http_status(503), http_status(418))
    print(http_status(200), http_status(404), http_status(503), http_status(418))
    # Expected: OK Not Found Server Error Unknown


# ---------- Deeper problems ----------

class Size(Enum):
    # SMALL = ("S", 250), MEDIUM = ("M", 350), LARGE = ("L", 500)
    SMALL = ("S", 250)
    MEDIUM = ("M", 350)
    LARGE = ("L", 500)

    # def __init__(self, label, ml): store both on self
    def __init__(self, label, ml):
        self.label = label
        self.ml = ml


def task5_enum_fields():
    # smallest = min((s for s in Size if s.ml >= 300), key=lambda s: s.ml)
    smallest = min((s for s in Size if s.ml >= 300), key= lambda s: s.ml)
    # print(smallest, Size.MEDIUM.label, Size.LARGE.ml)
    print(smallest, Size.MEDIUM.label, Size.LARGE.ml)
    # Expected: Size.MEDIUM M 500


class Op(Enum):
    # ADD = "+", SUB = "-", MUL = "*"
    ADD = "+"
    SUB = "-"
    MUL = "*"

    # def apply(self, a, b): use `match self:` with dotted cases (case Op.ADD: ...)
    def apply(self, a, b):
        match self:
            case Op.ADD:
                return a + b
            case Op.SUB:
                return a - b
            case Op.MUL:
                return a * b
        

def task6_enum_behaviour():
    # print(Op["ADD"].apply(2, 3), Op("-").apply(2, 3), Op.MUL.apply(2, 3))
    print(Op["ADD"].apply(2, 3), Op("-").apply(2, 3), Op.MUL.apply(2, 3))
    # Expected: 5 -1 6


def command(text):
    # match text.split():
    #   ["quit"] -> "bye" | ["go", d] -> f"move {d}" | ["pick", *items] -> f"pick {len(items)} items"
    #   _ -> "unknown"
    match text.split():
        case ["quit"]:
            return "bye"
        case ["go", d]:
            return f"move {d}"
        case ["pick", *items]:
            return f"pick {len(items)} items"
        case _:
            return "unknown"

def task7_sequence_patterns():
    # print command(...) for "quit", "go north", "pick key lamp", "dance", "go" (one per line)
    lines = ["quit", "go north", "pick key lamp", "dance", "go"]
    print(" | ".join(command(text) for text in lines))
    # for text in ["quit", "go north", "pick key lamp", "dance", "go"]:
    #     print(command(text))
    # Expected: bye | move north | pick 2 items | unknown | unknown



@dataclass
class Circle:
    r: float


@dataclass
class Rect:
    w: float
    h: float


def describe(shape):
    # Circle(r=0) -> "point"; Circle(r) -> f"circle {3.14159 * r * r}"
    #       Rect(w, h) if w == h -> f"square {w * h}"; Rect(w, h) -> f"rect {w * h}"; _ -> "unknown"
    match shape:
        case Circle(r=0):
            return "point"
        case Circle(r):
            return f"circle {3.14159 * r * r}"
        case Rect(w, h) if w == h:
            return f"square {w * h}"
        case Rect(w, h):
            return f"rect {w * h}"
        case _:
            return "unknown"



def task8_class_patterns():
    # print describe(...) for Circle(0), Circle(1), Rect(2, 3), Rect(4, 4), "abc"
    objects = [Circle(0), Circle(1), Rect(2, 3), Rect(4, 4), "abc"]
    print(" | ".join(describe(obj) for obj in objects))
    
    # print(" | ".join([5, 3, 2]))
    # Expected: point | circle 3.14159 | rect 6 | square 16 | unknown


if __name__ == "__main__":
    for task in (task1_basic_enum, task2_lookup, task3_iterate, task4_match_ints,
                 task5_enum_fields, task6_enum_behaviour, task7_sequence_patterns, task8_class_patterns):
        print(f"--- {task.__name__} ---")
        task()
