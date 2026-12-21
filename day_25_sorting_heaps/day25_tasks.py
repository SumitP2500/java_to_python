"""Day 25 tasks - sorting & heaps. Fill in each TODO, then run:
    python day_25_sorting_heaps/day25_tasks.py
"""
import heapq
import itertools
from collections import Counter
from dataclasses import dataclass
from operator import attrgetter, itemgetter


@dataclass
class Person:
    name: str
    age: int


@dataclass
class Emp:
    name: str
    dept: str
    salary: int


# ---------- Warm-ups ----------

def task1_sorted_vs_sort():
    # TODO: nums = [5, 2, 9, 1]
    #       print sorted(nums) and sorted(nums, reverse=True)
    #       result = nums.sort(); print result, nums   (sort() works in place and returns None)
    # Expected: [1, 2, 5, 9] | [9, 5, 2, 1] | None [1, 2, 5, 9]
    pass


def task2_key_len():
    # TODO: print sorted(["pear", "fig", "banana", "kiwi"], key=len)   (sort is stable)
    # Expected: ['fig', 'pear', 'kiwi', 'banana']
    pass


def task3_attrgetter():
    # TODO: people = [Person("Asha", 31), Person("Ben", 25), Person("Chen", 28)]
    #       print the NAMES sorted by age using key=attrgetter("age")
    # Expected: ['Ben', 'Chen', 'Asha']
    pass


def task4_heap_basics():
    # TODO: push 5, 1, 8, 3 with heapq.heappush into a list `heap`
    #       print heap[0] (the smallest), then pop all 4 with heappop and print the popped list
    # Expected: 1 | [1, 3, 5, 8]
    pass


# ---------- Deeper problems ----------

def task5_multi_key():
    # TODO: emps = [Emp("A","eng",100), Emp("B","hr",80), Emp("C","eng",120), Emp("D","hr",90), Emp("E","eng",100)]
    #       sort by dept ascending, then salary DESCENDING: key=lambda e: (e.dept, -e.salary)
    #       print the names
    # Expected: ['C', 'A', 'E', 'D', 'B']   (A before E: stable for equal keys)
    pass


def task6_nlargest():
    # TODO: counts = Counter("the cat and the dog and the bird".split())
    #       print heapq.nlargest(2, counts.items(), key=itemgetter(1))
    #       print heapq.nsmallest(3, [7, 2, 9, 4, 1])
    #       print names of heapq.nlargest(2, emps, key=attrgetter("salary"))   (emps from task 5)
    # Expected: [('the', 3), ('and', 2)] | [1, 2, 4] | ['C', 'A']
    pass


def task7_priority_queue():
    # TODO: tasks = [(2,"write"), (1,"plan"), (2,"test"), (3,"ship"), (1,"design")]
    #       push (priority, next(counter), name) so equal priorities pop in insertion order
    #       (counter = itertools.count()); pop all and print the names
    #       then a MAX-heap: push -v for v in (4, 9, 1); pop all and print the un-negated values
    # Expected: ['plan', 'design', 'write', 'test', 'ship'] | [9, 4, 1]
    pass


def task8_top_k_stream():
    # TODO: k = 3; keep a min-heap of at most k items while reading [5, 1, 9, 3, 7, 8, 2]
    #       (push, then heappop if len > k). Once len == k, record heap[0] (the k-th largest so far).
    #       print the recorded list, then the final heap sorted descending
    #       then print list(heapq.merge([1, 4, 7], [2, 5, 8], [3, 6, 9]))
    # Expected: [1, 3, 5, 7, 7] | [9, 8, 7] | [1, 2, 3, 4, 5, 6, 7, 8, 9]
    pass


if __name__ == "__main__":
    for task in (task1_sorted_vs_sort, task2_key_len, task3_attrgetter, task4_heap_basics,
                 task5_multi_key, task6_nlargest, task7_priority_queue, task8_top_k_stream):
        print(f"--- {task.__name__} ---")
        task()
