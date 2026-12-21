"""Day 14 tasks - Dunder Methods. Fill in each TODO, then run:
    python day_14_dunder_methods/day14_tasks.py
"""
from functools import total_ordering
from math import gcd


# ---------- Warm-ups ----------

class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    # TODO: __str__  -> f"({self.x}, {self.y})"
    # TODO: __repr__ -> f"Point(x={self.x}, y={self.y})"
    # TODO (task 2): __eq__ (isinstance check + compare tuples) and __hash__ (hash of tuple)


def task1_str_repr():
    # TODO: print(Point(1, 2)); print(repr(Point(1, 2))); print([Point(1, 2)])
    # Expected: (1, 2) | Point(x=1, y=2) | [Point(x=1, y=2)]
    pass


def task2_eq_hash():
    # TODO: print Point(1, 2) == Point(1, 2), len({Point(1, 2), Point(1, 2)}), Point(1, 2) is Point(1, 2)
    # Expected: True 1 False
    pass


class Playlist:
    def __init__(self, tracks):
        self.tracks = list(tracks)

    # TODO: __len__ and __getitem__ (delegate to self.tracks)


def task3_len_getitem():
    # TODO: p = Playlist(["a", "b", "c"]); print len(p), p[0], p[-1], p[0:2], "b" in p, list(p)
    # Expected: 3 a c ['a', 'b'] True ['a', 'b', 'c']
    pass


class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    # TODO: __add__ (Vector + Vector), __mul__ (Vector * k), __rmul__ (k * Vector)
    # TODO: __repr__ -> f"Vector({self.x}, {self.y})"


def task4_operators():
    # TODO: print Vector(1, 2) + Vector(3, 4), Vector(1, 2) * 3, 3 * Vector(1, 2)
    # Expected: Vector(4, 6) Vector(3, 6) Vector(3, 6)
    pass


# ---------- Deeper problems ----------

@total_ordering
class Version:
    def __init__(self, text):
        self.text = text
        # TODO: self.key = tuple(int(p) for p in text.split("."))
        self.key = ()

    # TODO: __eq__ comparing self.key (total_ordering derives the rest from __eq__ and __lt__)

    def __lt__(self, other):
        # TODO: return self.key < other.key
        pass


def task5_ordering():
    # TODO: versions = [Version(t) for t in ["1.10.0", "1.2.0", "1.2.10", "1.9"]]
    # TODO: print [v.text for v in sorted(versions)] and max(versions).text
    # TODO: print Version("1.2") <= Version("1.2.0"), Version("1.2") >= Version("1.2.0")
    # Expected: ['1.2.0', '1.2.10', '1.9', '1.10.0'] 1.10.0
    #           True False
    pass


class Money:
    def __init__(self, amount):
        self.amount = amount

    # TODO: __add__ (if other == 0 return self), __radd__ = __add__, __bool__, __repr__ -> Money(12)


def task6_radd_bool():
    # TODO: print sum([Money(5), Money(7)]), bool(Money(0)), bool(Money(3)), sum([])
    # Expected: Money(12) False True 0
    pass


class Multiplier:
    def __init__(self, k):
        self.k = k

    # TODO: __call__(self, x) -> x * self.k


class Counter:
    def __init__(self):
        self.n = 0

    # TODO: __call__(self) -> increment self.n and return it


def task7_call():
    # TODO: print list(map(Multiplier(3), [1, 2, 3])), callable(Multiplier(3))
    # TODO: c = Counter(); print c(), c(), c()
    # Expected: [3, 6, 9] True
    #           1 2 3
    pass


class Frac:
    def __init__(self, n, d=1):
        # TODO: g = gcd(n, d); self.n, self.d = n // g, d // g
        self.n, self.d = n, d

    # TODO: __add__, __eq__, __lt__ (cross-multiply), __hash__, __repr__ -> Frac(5, 6), __str__ -> 5/6


def task8_fraction():
    # TODO: a = Frac(1, 2) + Frac(1, 3); print str(a), repr(a), Frac(2, 4) == Frac(1, 2),
    #       len({Frac(2, 4), Frac(1, 2)})
    # TODO: print sorted([Frac(1, 2), Frac(1, 3), Frac(3, 4)])
    # Expected: 5/6 Frac(5, 6) True 1
    #           [Frac(1, 3), Frac(1, 2), Frac(3, 4)]
    pass


if __name__ == "__main__":
    for task in (task1_str_repr, task2_eq_hash, task3_len_getitem, task4_operators,
                 task5_ordering, task6_radd_bool, task7_call, task8_fraction):
        print(f"--- {task.__name__} ---")
        task()
