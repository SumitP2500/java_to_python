# Day 23 — pytest Basics

## Goal
Replace JUnit 5 with pytest: plain `assert`, fixtures, `parametrize`, and `pytest.raises`.

## Files

| File | Purpose |
| :--- | :--- |
| `day23_utils.py` | Functions and a `Cart` class under test. Already done, do not edit. |
| `day23_tasks.py` | Pytest-free warm-up: explore the utils and print values. Fill each `TODO`. |
| `test_day23.py` | Placeholder tests (all fail on purpose). Replace each `pytest.fail` with real checks. |

## Java-to-Python Mapping

| JUnit 5 | pytest |
| :--- | :--- |
| `@Test void shouldX()` | `def test_x():` (name starts with `test_`) |
| `assertEquals(exp, act)` | `assert act == exp` |
| `assertTrue(x)` | `assert x` |
| `assertThrows(E.class, () -> ...)` | `with pytest.raises(E):` |
| `@BeforeEach` | `@pytest.fixture` (injected by parameter name) |
| `@ParameterizedTest @CsvSource` | `@pytest.mark.parametrize("a, b", [...])` |
| `assertEquals(e, a, 0.001)` | `assert a == pytest.approx(e, rel=1e-3)` |
| `@TempDir Path dir` | `tmp_path` fixture |

Rules: files named `test_*.py`, functions named `test_*`; no test class needed; a plain `assert` shows a rich diff on failure; fixtures are re-created per test by default (`scope="function"`) so tests stay independent; a fixture can request another fixture as a parameter.
**Pitfall:** never compare floats with `==` — use `pytest.approx`. `with pytest.raises(E) as info:` exposes `info.value`; `match=` is a regex searched in the message.

## Java vs Python Snippets

**Basic test + assertThrows (tasks 1, 3)**
```java
@Test
void wordCountCountsRepeats() {
    assertEquals(Map.of("the", 2, "cat", 1), WordUtil.wordCount("the cat the"));
}

@Test
void negativeAgeRejected() {
    var ex = assertThrows(IllegalArgumentException.class, () -> parseAge("-5"));
    assertTrue(ex.getMessage().contains("must be"));
}
```
```python
def test_word_count_repeats():
    assert word_count("the cat the") == {"the": 2, "cat": 1}

def test_negative_age_rejected():
    with pytest.raises(ValueError, match="must be"):
        parse_age("-5")
```

**Parameterized tests (tasks 4, 7)**
```java
@ParameterizedTest
@CsvSource({"Racecar,true", "hello,false"})
void palindrome(String text, boolean expected) {
    assertEquals(expected, isPalindrome(text));
}
```
```python
@pytest.mark.parametrize("text, expected", [("Racecar", True), ("hello", False)])
def test_palindrome(text, expected):
    assert is_palindrome(text) == expected
```

**Fixture = @BeforeEach (tasks 5, 6)**
```java
private Cart cart;

@BeforeEach
void setUp() { cart = new Cart(); }

@Test
void startsEmpty() { assertEquals(0, cart.count()); }
```
```python
@pytest.fixture
def cart():
    return Cart()          # new object for every test that asks for it

def test_starts_empty(cart):   # injected by parameter NAME
    assert cart.count() == 0
```

**Temp files and float tolerance (tasks 7, 8)**
```java
@Test
void saves(@TempDir Path dir) throws IOException {
    Path file = dir.resolve("cart.csv");
    cart.save(file);
    assertEquals(List.of("pen,2.5,2"), Files.readAllLines(file));
}
assertEquals(0.3333, divide(1, 3), 0.001);
```
```python
def test_saves(tmp_path):
    file = tmp_path / "cart.csv"
    cart.save_csv(file)
    assert file.read_text().splitlines() == ["pen,2.5,2"]

assert safe_divide(1, 3) == pytest.approx(0.3333, rel=1e-3)
```

## Tasks

Each task: (a) print the value in `day23_tasks.py`, (b) write the matching test in `test_day23.py`.

1. **word_count** — `word_count("the cat the dog")`.
   Expected: `{'the': 2, 'cat': 1, 'dog': 1}`.
2. **safe_divide** — `safe_divide(10, 2)`, `safe_divide(1, 0)`, `safe_divide(1, 0, default=0)`.
   Expected: `5.0 None 0`.
3. **pytest.raises** — `parse_age("-5")` and `parse_age("abc")` both raise `ValueError`; print each message.
   Expected: `age must be >= 0` and `invalid literal for int() with base 10: 'abc'`.
4. **parametrize** — `is_palindrome` for `Racecar`, `A man, a plan, a canal: Panama`, `hello`, `""`.
   Expected: `[True, True, False, True]`; pytest shows 4 passed.
5. **Fixture** — a `cart` fixture plus `loaded_cart` (pen 2.5 x2, book 10) built on top of it.
   Expected: `15.0 3`.
6. **Fixture independence + KeyError** — `remove("x")` raises `KeyError`; after `remove("pen")` the total is `10.0`. Each test gets its own cart.
   Expected: `KeyError`, `10.0`.
7. **Parametrize with ids + approx** — table `(10,2,5.0) (7,2,3.5) (0,5,0.0) (5,0,None)`, the last with `pytest.param(..., id="zero-divisor")`; plus an `approx` test for `safe_divide(1, 3)`.
   Expected: `[5.0, 3.5, 0.0, None]`; pytest shows 5 passed for this task (`-v` shows `zero-divisor`).
8. **tmp_path** — save a cart (pen 2.5 x2, then book 10) to `tmp_path / "cart.csv"` and read the lines back.
   Expected: `pen,2.5,2` and `book,10.0,1`.

## Notes

- Install pytest first: `pip install pytest`; then run `pytest day_23_pytest_basics -v`.
- `test_day23.py` contains placeholder tests that **fail on purpose** until you complete them. Target: `17 passed` (hand-counted).
- `day23_tasks.py` needs no pytest; it only prints what each test should assert.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_23_pytest_basics/day23_tasks.py
pip install pytest
pytest day_23_pytest_basics -v
```

## Done When
- `day23_tasks.py` prints the expected values
- `pytest day_23_pytest_basics -v` reports `17 passed`
- Commit message starts with `day23`
