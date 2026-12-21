"""Day 23 - complete every test below (each starts as a deliberate failure). Run:
    pip install pytest
    pytest day_23_pytest_basics -v
Final goal: 17 passed.
"""
import pytest

from day23_utils import Cart, is_palindrome, parse_age, safe_divide, word_count


# ---------- Task 5 / 6 fixtures ----------

@pytest.fixture
def cart():
    # TODO: return a new, empty Cart()
    pytest.fail("TODO: return Cart()")


@pytest.fixture
def loaded_cart(cart):
    # TODO: cart.add("pen", 2.5, 2); cart.add("book", 10); return cart
    pytest.fail("TODO: fill the cart")


# ---------- Task 1 ----------

def test_word_count_basic():
    # TODO: assert word_count("the cat the dog") == {"the": 2, "cat": 1, "dog": 1}
    pytest.fail("TODO")


# ---------- Task 2 ----------

def test_safe_divide_default():
    # TODO: assert 3 things: (10, 2) -> 5.0 ; (1, 0) -> None ; (1, 0, default=0) -> 0
    pytest.fail("TODO")


# ---------- Task 3 ----------

def test_parse_age_negative():
    # TODO: with pytest.raises(ValueError, match="must be"): parse_age("-5")
    pytest.fail("TODO")


def test_parse_age_not_a_number():
    # TODO: with pytest.raises(ValueError): parse_age("abc")
    pytest.fail("TODO")


# ---------- Task 4 ----------

# TODO: add @pytest.mark.parametrize("text, expected", [...]) with 4 cases:
#       "Racecar" True | "A man, a plan, a canal: Panama" True | "hello" False | "" True
def test_is_palindrome():
    pytest.fail("TODO: add parametrize and use (text, expected) as arguments")


# ---------- Task 5 ----------

def test_cart_total_and_count(loaded_cart):
    # TODO: assert loaded_cart.total() == 15.0 and loaded_cart.count() == 3
    pytest.fail("TODO")


# ---------- Task 6 ----------

def test_cart_remove_missing_raises(cart):
    # TODO: with pytest.raises(KeyError): cart.remove("x")
    pytest.fail("TODO")


def test_cart_remove_existing(loaded_cart):
    # TODO: loaded_cart.remove("pen"); assert loaded_cart.total() == 10.0
    pytest.fail("TODO")


# ---------- Task 7 ----------

# TODO: add @pytest.mark.parametrize("a, b, expected", [...]) with 4 cases and ids:
#       (10, 2, 5.0) | (7, 2, 3.5) | (0, 5, 0.0) | pytest.param(5, 0, None, id="zero-divisor")
def test_safe_divide_table():
    pytest.fail("TODO")


def test_safe_divide_approx():
    # TODO: assert safe_divide(1, 3) == pytest.approx(0.3333, rel=1e-3)
    pytest.fail("TODO")


# ---------- Task 8 ----------

def test_save_csv(tmp_path):
    # TODO: build a Cart (pen 2.5 x2, book 10); file = tmp_path / "cart.csv"; cart.save_csv(file)
    #       assert file.read_text().splitlines() == ["pen,2.5,2", "book,10.0,1"]
    pytest.fail("TODO")
