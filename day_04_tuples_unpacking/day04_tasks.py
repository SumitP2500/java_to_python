"""Day 04 tasks - Tuples & Unpacking. Fill in each TODO, then run:
    python day_04_tuples_unpacking/day04_tasks.py
"""
from itertools import zip_longest  # used in task 8


# ---------- Warm-ups ----------

def task1_basics():
    # t = (1, "a"); print t[0], t[1]
    t = (1, "a")
    print(t[0])
    print(t[1])
    # try t[0] = 5 inside try/except TypeError and print the message
    try:
        t[0] = 5
    except TypeError as e:
        print(f"Updating tuple is not allowed: {e}")
    
    # create a one-item tuple and print its type
    t2 = (1, )
    print(f"Tuple type: {type(t2)}")
    print(f"is t2 a tuple: {isinstance(t2, tuple)}")

def task2_unpacking():
    a, b = 1, 2
    # swap a and b without a temp variable
    a, b = b, a
    print(f"Value of (a,b) after swap: {a},{b}")

    nums = (1, 2, 3, 4, 5)
    l, *m, n = nums
    print(f"{l} {m} {n}")
    # first, *middle, last = nums -> print all three
    # Expected: 1 [2, 3, 4] 5

def task3_enumerate():
    fruits = ["apple", "banana", "cherry"]
    # print "1. apple", "2. banana", "3. cherry" using enumerate(start=1)
    for i, fruit in enumerate(fruits, 1):
        print(f"{i}. {fruit}") 


def task4_zip():
    names = ["Asha", "Ravi", "Meera"]
    scores = [90, 75, 82]
    # build dict(zip(names, scores)); print each pair as "Asha -> 90"
    for name, score in zip(names, scores):
        print(f"{name} -> {score}")

    for name, score in dict(zip(names, scores)).items():
        print(f"{name} -> {score}")

# ---------- Deeper problems ----------

def stats(nums) -> tuple:
    return min(nums), max(nums), sum(nums)/len(nums)


def task5_stats():
    # unpack stats([4, 8, 15, 16, 23, 42]) into lo, hi, avg and print them
    lo, hi, avg = stats([4, 8, 15, 16, 23, 42])
    print(f"{lo} {hi} {avg}")
    # Expected: 4 42 18.0


def task6_nested_unpacking():
    points = [("Asha", (10, 20)), ("Ravi", (30, 40))]
    # for name, (x, y) in points -> print "Asha at x=10, y=20"
    for name, (x, y) in points:
        print(f"{name} at x={x}, y={y}")


def task7_tuple_keys():
    visits = [("Pune", "Mon"), ("Mumbai", "Mon"), ("Pune", "Mon"),
              ("Pune", "Tue"), ("Mumbai", "Mon"), ("Pune", "Mon")]
    # TODO: count visits per (city, day) tuple
    count_visited = {}
    for visit in visits:
        count_visited[visit] = count_visited.setdefault(visit, 0) + 1
    print(count_visited)
    print(max(count_visited.items(), key=lambda kv: kv[1]))
            
    # print the busiest pair
    # Expected: {("Pune","Mon"): 3, ("Mumbai","Mon"): 2, ("Pune","Tue"): 1}
    #           busiest -> ("Pune", "Mon") with 3
    # Hint: max(counts.items(), key=lambda kv: kv[1])


def task8_parallel_lists():
    ids = [1, 2, 3, 4]
    names = ["Asha", "Ravi"]
    marks = [90, 80, 70]
    # (a) list(zip(ids, names, marks)) -> note it stops at shortest
    print(list(zip(ids, names, marks)))
    # (b) list(zip_longest(ids, names, marks, fillvalue="-"))
    print(list(zip_longest(ids, names, marks, fillvalue="-")))

    # (c) pairs = [("a", 1), ("b", 2)]; split into letters, numbers using zip(*pairs)
    pairs = [("a", 1), ("b", 2)]
    for p in zip(*pairs):
        print(p)
    # Expected (c): ("a", "b") (1, 2)


if __name__ == "__main__":
    for task in (task1_basics, task2_unpacking, task3_enumerate, task4_zip,
                 task5_stats, task6_nested_unpacking, task7_tuple_keys,
                 task8_parallel_lists):
        print(f"--- {task.__name__} ---")
        result = task()
        if result is not None:
            print(result)
