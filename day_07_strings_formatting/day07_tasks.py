"""Day 07 tasks - Strings & Formatting. Fill in each TODO, then run:
    python day_07_strings_formatting/day07_tasks.py
"""


# ---------- Warm-ups ----------

def task1_fstring_basics():
    name, price, ratio = "Asha", 1234.5, 0.256
    # print these four lines using f-strings
    #   Asha
    #   1,234.50
    #   25.6%
    #   '      Asha'   (right-aligned, width 10)
    print(name)
    print(f"{price:,.2f}")
    print(f"{ratio:.1%}")
    print(f"'{name:>10}'")

def task2_slicing():
    ts = "2025-01-15T10:30:00"
    # print date, time, year, last 2 chars, reversed string
    # Expected: 2025-01-15 | 10:30:00 | 2025 | 00 | 00:03:01T51-10-5202
    print(ts[:10], ts[-8:], ts[:4], ts[-2:], ts[::-1], sep=" | ")


def task3_clean_and_check():
    s = "  Hello, World  "
    # strip -> lower -> print startswith("hello") -> replace "world" with "python"
    s = s.strip().lower()
    print(f"{s.startswith('hello')} and {s.replace('world','python')}")
    # Expected: True and "hello, python"


def task4_split_join():
    s = "java,python,,go"
    # split on ",", drop empty items, join with " | "
    clean = [p for p in s.split(",") if p]
    print(" | ".join(clean)) 
    # Expected: java | python | go


# ---------- Deeper problems ----------

def task5_parse_log_line(line="2025-01-15 10:30:05 [ERROR] db: connection lost") -> dict:
    # return a dict. Use split / partition only (no regex).
    # Expected:
    # {"date": "2025-01-15", "time": "10:30:05", "level": "ERROR",
    #  "module": "db", "message": "connection lost"}
    # Watch out: message may contain ":" too -> split only once.
    date, time, level, rest = line.split(" ",3)
    module, _, message = rest.partition(":")
    return {"date": date, "time": time, "level": level.strip("[]"), 
            "module": module, "message": message.strip()}


def task6_parse_csv_line(line='1, Asha ,  "Pune" ,4500.50'):
    # return [1, "Asha", "Pune", 4500.5]
    # strip spaces, remove quotes, int for first, float for last
    cols = [c.strip() for c in line.split(",")]
    return [int(cols[0]), cols[1], cols[2].strip('"'), float(cols[3])]




def task7_print_table(rows=None):
    rows = rows or [
        {"name": "Pen", "qty": 10, "price": 1.5},
        {"name": "Notebook", "qty": 3, "price": 45.0},
        {"name": "Bag", "qty": 1, "price": 799.99},
    ]
    # print aligned table with f-string format specs only
    #   name  -> left, width 10
    #   qty   -> right, width 5
    #   price -> right, width 10, 2 decimals
    # then a TOTAL row (sum of qty * price)
    for r in rows:
        print(f"{r.get('name'):<10} {r.get('qty'):>5} {r.get('price'):>10.2f}")
    total = sum(int(r.get('qty'))*float(r.get('price')) for r in rows)
    print(f"{'TOTAL':<10} {'':>5} {total:>10.2f}")


def is_palindrome(s):
    # ignore case, spaces, punctuation
    # is_palindrome("A man, a plan, a canal: Panama") -> True
    # is_palindrome("hello") -> False
    a = "".join(ch.lower() for ch in s if ch.isalnum())
    return a == a[::-1]


def truncate(s, n):
    # if len(s) > n return s[:n-3] + "...", else s
    return s[:n-3] + "..." if len(s) > n else s


def snake_to_camel(s):
    # "user_first_name" -> "userFirstName"
    first, *rest = s.split("_")
    return first + "".join(w.capitalize() for w in rest)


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
