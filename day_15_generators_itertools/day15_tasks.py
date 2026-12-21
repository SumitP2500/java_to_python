"""Day 15 tasks - Generator Expressions & itertools. Fill in each TODO, then run:
    python day_15_generators_itertools/day15_tasks.py
"""
from itertools import (accumulate, chain, combinations, count, groupby, islice,
                       pairwise, permutations, product, takewhile)


# ---------- Warm-ups ----------

def task1_generator_expression():
    # TODO: print(type(n * n for n in range(1, 6)))  -> wrap the expression in its own parentheses
    # TODO: print(sum(n * n for n in range(1, 6)))
    # Expected: <class 'generator'> | 55
    pass


def task2_count_islice():
    # TODO: print(list(islice(count(10, 5), 4)))
    # Expected: [10, 15, 20, 25]
    pass


def task3_chain_zip():
    # TODO: print(list(chain([1, 2], [3], [4, 5])))
    # TODO: print(list(zip("abc", [1, 2, 3])))
    # Expected: [1, 2, 3, 4, 5] | [('a', 1), ('b', 2), ('c', 3)]
    pass


def task4_combinatorics():
    # TODO: print(list(combinations("abc", 2)))
    # TODO: print(len(list(permutations([1, 2, 3]))))
    # TODO: print(list(product("ab", [1, 2])))
    # Expected: [('a', 'b'), ('a', 'c'), ('b', 'c')] | 6 | [('a', 1), ('a', 2), ('b', 1), ('b', 2)]
    pass


# ---------- Deeper problems ----------

def task5_groupby():
    words = ["apple", "avocado", "banana", "blueberry", "cherry", "apricot"]
    # TODO (a): key = lambda w: w[0]; for letter, grp in groupby(sorted(words, key=key), key=key):
    #           print(letter, list(grp))
    # TODO (b): print([k for k, _ in groupby(words, key=key)])   # unsorted -> repeated key
    # Expected: a ['apple', 'avocado', 'apricot']
    #           b ['banana', 'blueberry']
    #           c ['cherry']
    #           ['a', 'b', 'c', 'a']
    pass


def task6_lazy_pipeline():
    # TODO: squares of even numbers from count(1), stop when a square is >= 100 (takewhile)
    # TODO: print(list(...))
    # Expected: [4, 16, 36, 64]
    pass


def task7_accumulate():
    data = [3, 1, 4, 1, 5]
    # TODO: print running sum, running max (accumulate(data, max)), running sum with initial=100
    # Expected: [3, 4, 8, 9, 14] | [3, 3, 4, 4, 5] | [100, 103, 104, 108, 109, 114]
    pass


def batched(iterable, n):
    # TODO: it = iter(iterable); while batch := tuple(islice(it, n)): yield batch
    return iter(())


def task8_batches_windows():
    # TODO: print(list(batched(range(7), 3)))
    # TODO: pairs = list(pairwise([1, 4, 9, 16])); print(pairs); print([b - a for a, b in pairs])
    # Expected: [(0, 1, 2), (3, 4, 5), (6,)] | [(1, 4), (4, 9), (9, 16)] | [3, 5, 7]
    pass


if __name__ == "__main__":
    for task in (task1_generator_expression, task2_count_islice, task3_chain_zip,
                 task4_combinatorics, task5_groupby, task6_lazy_pipeline,
                 task7_accumulate, task8_batches_windows):
        print(f"--- {task.__name__} ---")
        task()
