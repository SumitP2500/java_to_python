"""Day 23 tasks - pytest basics (pytest-free warm-up). Fill in each TODO, then run:
    python day_23_pytest_basics/day23_tasks.py
Here you only EXPLORE the functions in day23_utils.py and print what a test would assert.
The real tests go into test_day23.py (run with pytest).
"""
import os
import tempfile

from day23_utils import Cart, is_palindrome, parse_age, safe_divide, word_count


# ---------- Warm-ups ----------

def task1_word_count():
    # TODO: print word_count("the cat the dog")
    # Expected: {'the': 2, 'cat': 1, 'dog': 1}
    pass


def task2_safe_divide():
    # TODO: print safe_divide(10, 2), safe_divide(1, 0), safe_divide(1, 0, default=0)
    # Expected: 5.0 None 0
    pass


def task3_raises():
    # TODO: for each text in ("-5", "abc"): try parse_age(text), except ValueError as e -> print(e)
    # Expected: age must be >= 0 | invalid literal for int() with base 10: 'abc'
    pass


def task4_palindromes():
    # TODO: print [is_palindrome(x) for x in ("Racecar", "A man, a plan, a canal: Panama", "hello", "")]
    # Expected: [True, True, False, True]
    pass


# ---------- Deeper problems ----------

def task5_cart_total():
    # TODO: cart = Cart(); cart.add("pen", 2.5, 2); cart.add("book", 10); print cart.total(), cart.count()
    # Expected: 15.0 3
    pass


def task6_cart_remove():
    # TODO: fresh cart with pen (2.5 x2) and book (10); try cart.remove("x") -> on KeyError print "KeyError"
    #       then cart.remove("pen") and print cart.total()
    # Expected: KeyError | 10.0
    pass


def task7_divide_table():
    # TODO: print [safe_divide(a, b) for a, b in [(10, 2), (7, 2), (0, 5), (5, 0)]]
    # Expected: [5.0, 3.5, 0.0, None]
    pass


def task8_save_csv():
    # TODO: cart with pen (2.5 x2) then book (10); save_csv() into a temp file; print each line read back
    # Hint: path = os.path.join(tempfile.mkdtemp(), "cart.csv")
    # Expected: pen,2.5,2 | book,10.0,1
    pass


if __name__ == "__main__":
    for task in (task1_word_count, task2_safe_divide, task3_raises, task4_palindromes,
                 task5_cart_total, task6_cart_remove, task7_divide_table, task8_save_csv):
        print(f"--- {task.__name__} ---")
        task()
