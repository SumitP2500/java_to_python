"""Day 02 tasks - Dicts & Comprehensions. Fill in each TODO, then run:
    python day_02_dicts_comprehensions/day02_tasks.py
"""
from collections import Counter  # used in task 2


def task1_basics():
    # TODO: build {"apple": 3, "banana": 5}
    # print d["apple"], d.get("mango"), d.get("mango", 0)
    # check "banana" in d, add a key, delete a key
    pass


def task2_word_frequency():
    words = ["java", "python", "java", "api", "python", "java"]
    # TODO: (a) count using d.get(w, 0) + 1
    # TODO: (b) count using Counter(words)
    # Expected: java=3, python=2, api=1
    pass


def task3_group_by_length():
    words = ["api", "java", "go", "python", "rust"]
    # TODO: group by len(word) using setdefault
    # Expected: {3: ["api"], 4: ["java", "rust"], 2: ["go"], 6: ["python"]}
    pass


def task4_comprehension():
    words = [" api ", "", "java", "  ", "python"]
    # TODO: {word: len(word)} after strip, skip blanks (one comprehension)
    # Expected: {"api": 3, "java": 4, "python": 6}
    pass


def task5_sorted_items():
    counts = {"java": 3, "python": 2, "api": 1}
    # TODO: print "key: value" per entry, sorted by count descending
    # hint: sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    pass


def task6_invert():
    d = {"a": 1, "b": 2}
    # TODO: invert using a comprehension
    # Expected: {1: "a", 2: "b"}
    pass


if __name__ == "__main__":
    for task in (task1_basics, task2_word_frequency, task3_group_by_length,
                 task4_comprehension, task5_sorted_items, task6_invert):
        print(f"--- {task.__name__} ---")
        task()
