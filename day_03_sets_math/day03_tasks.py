"""Day 03 tasks - Sets & Set Math. Fill in each TODO, then run:
    python day_03_sets_math/day03_tasks.py
"""


# ---------- Warm-ups ----------

def task1_basics():
    # TODO: create {1, 2, 3}; add 4; add 2 again; discard 10; print 3 in s; print len(s)
    # TODO: create an empty set the correct way and print its type
    # Expected: {1, 2, 3, 4}, True, 4, <class 'set'>
    pass


def task2_set_math():
    a, b = {1, 2, 3, 4}, {3, 4, 5, 6}
    # TODO: print union, intersection, a - b, b - a, symmetric difference
    # Expected: {1..6}, {3, 4}, {1, 2}, {5, 6}, {1, 2, 5, 6}
    pass


def task3_dedupe():
    items = [3, 1, 3, 2, 1]
    # TODO: (a) with set()                      -> order not guaranteed
    # TODO: (b) order preserving (dict.fromkeys) -> [3, 1, 2]
    pass


def task4_set_comprehension():
    words = ["Java", "java", " API", "api ", ""]
    # TODO: set of lower-case, stripped, non-empty words
    # Expected: {"java", "api"}
    pass


# ---------- Deeper problems ----------

def task5_dedupe_records():
    users = [
        {"id": 1, "email": "a@x.com"},
        {"id": 2, "email": "B@x.com"},
        {"id": 3, "email": "A@X.com"},
        {"id": 4, "email": "c@x.com"},
        {"id": 5, "email": "b@x.com"},
    ]
    # TODO: keep first record per email (ignore case), preserve order
    # Expected ids: [1, 2, 4]
    # Hint: keep a `seen` set of lower-cased emails
    pass


def task6_diff_report():
    yesterday = [101, 102, 103, 104]
    today = [102, 104, 105, 106]
    # TODO: print added, removed, unchanged as sorted lists
    # Expected: added=[105, 106] removed=[101, 103] unchanged=[102, 104]
    pass


def task7_permissions():
    required = {"read", "write"}
    user = {"read", "delete"}
    # TODO: print has_all (required <= user), missing (required - user), extra (user - required)
    # Expected: False, {"write"}, {"delete"}
    # Then try user = {"read", "write", "admin"} -> True, set(), {"admin"}
    pass


def task8_tag_matcher():
    articles = {
        "Intro to Python": {"python", "beginner", "tutorial"},
        "Java vs Python": {"java", "python", "comparison"},
        "Advanced Java": {"java", "jvm", "performance"},
        "Python Tips": {"python", "tutorial", "tips"},
    }
    query = {"python", "tutorial", "beginner"}
    # TODO: titles sharing >= 2 tags with query, ranked by overlap (highest first)
    # Expected: [("Intro to Python", 3), ("Python Tips", 2)]
    pass


if __name__ == "__main__":
    for task in (task1_basics, task2_set_math, task3_dedupe, task4_set_comprehension,
                 task5_dedupe_records, task6_diff_report, task7_permissions,
                 task8_tag_matcher):
        print(f"--- {task.__name__} ---")
        result = task()
        if result is not None:
            print(result)
