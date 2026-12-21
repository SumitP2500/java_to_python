"""Day 23 - small functions and a class under test. Already implemented; do NOT edit.
You write the tests for them in test_day23.py.
"""


def word_count(text):
    """Return {word: count}, lower-cased, split on whitespace."""
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def safe_divide(a, b, default=None):
    """a / b, or `default` when b is 0."""
    if b == 0:
        return default
    return a / b


def parse_age(text):
    """Convert text to an int age. Raises ValueError for non-numbers and negatives."""
    age = int(text)  # int("abc") raises ValueError by itself
    if age < 0:
        raise ValueError("age must be >= 0")
    return age


def is_palindrome(text):
    """Ignore case and non-alphanumeric characters."""
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned == cleaned[::-1]


class Cart:
    def __init__(self):
        self._items = {}  # name -> (price, qty)

    def add(self, name, price, qty=1):
        old_qty = self._items[name][1] if name in self._items else 0
        self._items[name] = (float(price), old_qty + qty)

    def remove(self, name):
        del self._items[name]  # raises KeyError if missing

    def count(self):
        return sum(qty for _, qty in self._items.values())

    def total(self):
        return sum(price * qty for price, qty in self._items.values())

    def save_csv(self, path):
        with open(path, "w", encoding="utf-8") as f:
            for name, (price, qty) in self._items.items():
                f.write(f"{name},{price},{qty}\n")
