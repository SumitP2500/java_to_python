"""Day 18 tasks - Generics & Typing. Fill in each TODO, then run:
    python day_18_generics_typing/day18_tasks.py
Note: type hints are NOT enforced at runtime - run `mypy` / your IDE to check them.
"""
from collections import OrderedDict
from typing import Callable, Generic, Optional, TypeVar

T = TypeVar("T")
K = TypeVar("K")
V = TypeVar("V")


# ---------- Warm-ups ----------

def first(items: list[T]) -> T:
    # TODO: return the first element
    pass


def task1_first():
    # TODO: print first([3, 1, 2]) and first(["a", "b"])
    # Expected: 3 | a
    pass


def lengths(words: list[str]) -> dict[str, int]:
    # TODO: return {word: len(word)} using a dict comprehension
    pass


def task2_builtin_generics():
    # TODO: print lengths(["hi", "python"])
    # Expected: {'hi': 2, 'python': 6}
    pass


def find(items: list[T], pred: Callable[[T], bool]) -> Optional[T]:
    # TODO: return first item where pred(item) is True, else None
    pass


def task3_optional():
    # TODO: print find([1, 3, 4, 5], lambda x: x % 2 == 0) and find([1, 3], lambda x: x % 2 == 0)
    # Expected: 4 | None
    pass


def apply_twice(f: Callable[[int], int], x: int) -> int:
    # TODO: return f(f(x))
    pass


def task4_callable():
    # TODO: print apply_twice(lambda n: n * 2, 5)
    # Expected: 20
    pass


# ---------- Deeper problems ----------

class Box(Generic[T]):
    def __init__(self, value: T):
        self.value = value

    def map(self, fn: Callable[[T], V]) -> "Box[V]":
        # TODO: return a NEW Box holding fn(self.value)
        pass

    def get(self) -> T:
        # TODO: return the value
        pass

    def __repr__(self) -> str:
        # TODO: return f"Box({self.value!r})"
        pass


def task5_box():
    # TODO: print Box(3).map(lambda x: x * 2)
    # TODO: print Box(5).map(lambda x: x + 1).map(str).get()  (note the quotes via repr)
    # Expected: Box(6) | '6'
    pass


def max_by(items: list[T], key: Callable[[T], K]) -> T:
    # TODO: return the item with the largest key(item) - do NOT use max(key=...), loop yourself
    pass


def task6_max_by():
    # TODO: print max_by(["pear", "fig", "banana"], key=len)
    # TODO: print max_by([(1, "a"), (3, "b"), (2, "c")], key=lambda p: p[0])
    # Expected: banana | (3, 'b')
    pass


class Repository(Generic[K, V]):
    def __init__(self) -> None:
        self._items: dict[K, V] = {}

    def add(self, key: K, value: V) -> None:
        # TODO: store the value
        pass

    def get(self, key: K) -> Optional[V]:
        # TODO: return value or None
        pass

    def remove(self, key: K) -> bool:
        # TODO: delete and return True; return False if key is missing
        pass

    def all(self) -> list[V]:
        # TODO: return values in insertion order
        pass

    def __len__(self) -> int:
        # TODO: number of items
        pass


def task7_repository():
    # TODO: repo = Repository[int, str](); add (1, "Asha"), (2, "Ravi")
    # TODO: print repo.get(1), repo.get(9), repo.all(), len(repo), repo.remove(2), repo.remove(2), len(repo)
    # Expected: Asha None ['Asha', 'Ravi'] 2 True False 1
    pass


class LruCache(Generic[K, V]):
    """Fixed capacity; evicts the least-recently-used key. Hint: OrderedDict.move_to_end / popitem(last=False)."""

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self._data: "OrderedDict[K, V]" = OrderedDict()

    def put(self, key: K, value: V) -> None:
        # TODO: insert/update, mark as most recent, evict oldest if over capacity
        pass

    def get(self, key: K) -> Optional[V]:
        # TODO: return value (and mark as most recent) or None
        pass

    def keys(self) -> list[K]:
        # TODO: keys from least to most recently used
        pass


def task8_lru_cache():
    # TODO: c = LruCache[str, int](2); put a=1, b=2; print c.get("a"); put c=3 (evicts "b")
    # TODO: print c.get("b"), c.keys()
    # Expected: 1 | None ['a', 'c']
    pass


if __name__ == "__main__":
    for task in (task1_first, task2_builtin_generics, task3_optional, task4_callable,
                 task5_box, task6_max_by, task7_repository, task8_lru_cache):
        print(f"--- {task.__name__} ---")
        task()
