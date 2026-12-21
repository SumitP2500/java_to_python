"""Day 26 tasks - copy & mutability. Fill in each TODO / fix each BUG, then run:
    python day_26_copy_mutability/day26_tasks.py
"""
import copy


# ---------- Warm-ups ----------

def task1_alias():
    # TODO: a = [1, 2, 3]; b = a; b.append(4); print a, a is b
    # Expected: [1, 2, 3, 4] True
    pass


def task2_shallow_copies():
    # TODO: a = [1, 2, 3]; make 4 copies: a.copy(), list(a), a[:], copy.copy(a)
    #       append 9 to EACH copy, then print a (flat list of ints -> shallow copy is enough)
    # Expected: [1, 2, 3]
    pass


def task3_shallow_nested():
    # TODO: m = [[1, 2], [3, 4]]; m2 = copy.copy(m); m2[0][0] = 99
    #       print m, then print m[0] is m2[0]   (inner lists are shared!)
    # Expected: [[99, 2], [3, 4]] | True
    pass


def task4_deepcopy():
    # TODO: same as task 3 but m2 = copy.deepcopy(m); print m and m2
    # Expected: [[1, 2], [3, 4]] [[99, 2], [3, 4]]
    pass


# ---------- Deeper problems (fix the intentional bugs) ----------

def make_grid(rows, cols):
    # BUG: every row is the SAME list object. TODO: fix with a list comprehension
    return [[0] * cols] * rows


def task5_grid():
    # TODO: grid = make_grid(3, 3); grid[0][0] = 1; print grid
    # Expected after the fix: [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
    pass


class Basket:
    tags = []  # BUG: class attribute -> shared by ALL instances. TODO: move into __init__

    def add(self, tag):
        self.tags.append(tag)


def task6_class_attribute():
    # TODO: p, q = Basket(), Basket(); p.add("x"); print p.tags, q.tags
    # Expected after the fix: ['x'] []
    pass


def give_bonus(employees):
    # BUG: mutates the caller's dicts. TODO: return a NEW list of NEW dicts instead,
    #      e.g. [{**e, "salary": int(e["salary"] * 1.1)} for e in employees]
    for e in employees:
        e["salary"] = int(e["salary"] * 1.1)
    return employees


def task7_no_side_effects():
    # TODO: emps = [{"name": "a", "salary": 100}, {"name": "b", "salary": 200}]
    #       raised = give_bonus(emps); print [e["salary"] for e in emps], then for raised
    # Expected after the fix: [100, 200] [110, 220]
    pass


def task8_deepcopy_memo_and_tuple_trap():
    # TODO part 1 (cycle): node = {"name": "a", "children": []}; node["children"].append(node)
    #       c = copy.deepcopy(node); print c["children"][0] is c, c is node
    # TODO part 2 (shared ref): shared = [1]; d = {"x": shared, "y": shared}; dd = copy.deepcopy(d)
    #       print dd["x"] is dd["y"], dd["x"] is shared
    # TODO part 3 (tuple trap): t = ([1], 2); try: t[0] += [5]  except TypeError as e: print e, t
    # Expected: True False | True False | 'tuple' object does not support item assignment ([1, 5], 2)
    pass


if __name__ == "__main__":
    for task in (task1_alias, task2_shallow_copies, task3_shallow_nested, task4_deepcopy,
                 task5_grid, task6_class_attribute, task7_no_side_effects,
                 task8_deepcopy_memo_and_tuple_trap):
        print(f"--- {task.__name__} ---")
        task()
