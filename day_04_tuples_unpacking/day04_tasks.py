"""Day 04 tasks - Tuples & Unpacking. Fill in each TODO, then run:
    python day_04_tuples_unpacking/day04_tasks.py
"""
from itertools import zip_longest  # used in task 8


# ---------- Warm-ups ----------

def task1_basics():
    # TODO: t = (1, "a"); print t[0], t[1]
    # TODO: try t[0] = 5 inside try/except TypeError and print the message
    # TODO: create a one-item tuple and print its type
    pass


def task2_unpacking():
    a, b = 1, 2
    # TODO: swap a and b without a temp variable
    nums = (1, 2, 3, 4, 5)
    # TODO: first, *middle, last = nums -> print all three
    # Expected: 1 [2, 3, 4] 5
    pass


def task3_enumerate():
    fruits = ["apple", "banana", "cherry"]
    # TODO: print "1. apple", "2. banana", "3. cherry" using enumerate(start=1)
    pass


def task4_zip():
    names = ["Asha", "Ravi", "Meera"]
    scores = [90, 75, 82]
    # TODO: build dict(zip(names, scores)); print each pair as "Asha -> 90"
    pass


# ---------- Deeper problems ----------

def stats(nums):
    # TODO: return (min, max, average) as a tuple
    pass


def task5_stats():
    # TODO: unpack stats([4, 8, 15, 16, 23, 42]) into lo, hi, avg and print them
    # Expected: 4 42 18.0
    pass


def task6_nested_unpacking():
    points = [("Asha", (10, 20)), ("Ravi", (30, 40))]
    # TODO: for name, (x, y) in points -> print "Asha at x=10, y=20"
    pass


def task7_tuple_keys():
    visits = [("Pune", "Mon"), ("Mumbai", "Mon"), ("Pune", "Mon"),
              ("Pune", "Tue"), ("Mumbai", "Mon"), ("Pune", "Mon")]
    # TODO: count visits per (city, day) tuple
    # TODO: print the busiest pair
    # Expected: {("Pune","Mon"): 3, ("Mumbai","Mon"): 2, ("Pune","Tue"): 1}
    #           busiest -> ("Pune", "Mon") with 3
    # Hint: max(counts.items(), key=lambda kv: kv[1])
    pass


def task8_parallel_lists():
    ids = [1, 2, 3, 4]
    names = ["Asha", "Ravi"]
    marks = [90, 80, 70]
    # TODO: (a) list(zip(ids, names, marks)) -> note it stops at shortest
    # TODO: (b) list(zip_longest(ids, names, marks, fillvalue="-"))
    # TODO: (c) pairs = [("a", 1), ("b", 2)]; split into letters, numbers using zip(*pairs)
    # Expected (c): ("a", "b") (1, 2)
    pass


if __name__ == "__main__":
    for task in (task1_basics, task2_unpacking, task3_enumerate, task4_zip,
                 task5_stats, task6_nested_unpacking, task7_tuple_keys,
                 task8_parallel_lists):
        print(f"--- {task.__name__} ---")
        result = task()
        if result is not None:
            print(result)
