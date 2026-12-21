"""Day 07 tasks - Strings & Formatting. Fill in each TODO, then run:
    python day_07_strings_formatting/day07_tasks.py
"""


# ---------- Warm-ups ----------

def task1_fstring_basics():
    name, price, ratio = "Asha", 1234.5, 0.256
    # TODO: print these four lines using f-strings
    #   Asha
    #   1,234.50
    #   25.6%
    #   '      Asha'   (right-aligned, width 10)
    pass


def task2_slicing():
    ts = "2025-01-15T10:30:00"
    # TODO: print date, time, year, last 2 chars, reversed string
    # Expected: 2025-01-15 | 10:30:00 | 2025 | 00 | 00:03:01T51-10-5202
    pass


def task3_clean_and_check():
    s = "  Hello, World  "
    # TODO: strip -> lower -> print startswith("hello") -> replace "world" with "python"
    # Expected: True and "hello, python"
    pass


def task4_split_join():
    s = "java,python,,go"
    # TODO: split on ",", drop empty items, join with " | "
    # Expected: java | python | go
    pass


# ---------- Deeper problems ----------

def task5_parse_log_line(line="2025-01-15 10:30:05 [ERROR] db: connection lost"):
    # TODO: return a dict. Use split / partition only (no regex).
    # Expected:
    # {"date": "2025-01-15", "time": "10:30:05", "level": "ERROR",
    #  "module": "db", "message": "connection lost"}
    # Watch out: message may contain ":" too -> split only once.
    pass


def task6_parse_csv_line(line='1, Asha ,  "Pune" ,4500.50'):
    # TODO: return [1, "Asha", "Pune", 4500.5]
    # strip spaces, remove quotes, int for first, float for last
    pass


def task7_print_table(rows=None):
    rows = rows or [
        {"name": "Pen", "qty": 10, "price": 1.5},
        {"name": "Notebook", "qty": 3, "price": 45.0},
        {"name": "Bag", "qty": 1, "price": 799.99},
    ]
    # TODO: print aligned table with f-string format specs only
    #   name  -> left, width 10
    #   qty   -> right, width 5
    #   price -> right, width 10, 2 decimals
    # then a TOTAL row (sum of qty * price)
    pass


def is_palindrome(s):
    # TODO: ignore case, spaces, punctuation
    # is_palindrome("A man, a plan, a canal: Panama") -> True
    # is_palindrome("hello") -> False
    pass


def truncate(s, n):
    # TODO: if len(s) > n return s[:n-3] + "...", else s
    # truncate("python rocks", 8) -> "pytho..."
    pass


def snake_to_camel(s):
    # TODO: "user_first_name" -> "userFirstName"
    pass


def task8_text_utils():
    print(is_palindrome("A man, a plan, a canal: Panama"), is_palindrome("hello"))
    print(truncate("python rocks", 8), truncate("hi", 8))
    print(snake_to_camel("user_first_name"))


if __name__ == "__main__":
    for task in (task1_fstring_basics, task2_slicing, task3_clean_and_check,
                 task4_split_join, task5_parse_log_line, task6_parse_csv_line,
                 task7_print_table, task8_text_utils):
        print(f"--- {task.__name__} ---")
        result = task()
        if result is not None:
            print(result)
