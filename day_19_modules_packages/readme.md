# Day 19 — Modules & Packages

## Goal
Replace Java `package`/`import`/access modifiers with Python modules, `__init__.py`, `__all__`, and absolute vs relative imports — by splitting code into a small `shop` package.

## Files

| File | Purpose |
| :--- | :--- |
| `day19_tasks.py` | Runner with task stubs. Fill each `TODO`. |
| `shop/__init__.py` | Marks the package; task 6 re-exports the public API. |
| `shop/models.py` | `Product` dataclass (task 3). |
| `shop/utils.py` | `format_price`, `line_total`, `__all__` (tasks 4, 7). |
| `shop/cart.py` | `Cart` using relative imports (task 5). |
| `shop/report.py` | `build_report` + `main()` (task 8). |
| `shop/__main__.py` | Lets you run `python -m shop` (task 8). |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `package com.shop;` | folder `shop/` (with `__init__.py`) |
| one public class per file | any number of classes/functions per module |
| `import com.shop.Cart;` | `from shop.cart import Cart` |
| `import com.shop.*;` | `from shop import *` (limited by `__all__`) |
| `public` / package-private | no keywords: `_name` = private by convention, `__all__` = public list |
| classpath | `sys.path` (script folder first) |
| `public static void main` | `if __name__ == "__main__":` |

Rules: file `utils.py` is module `utils`; a folder with `__init__.py` is a package. `__init__.py` runs on first import of the package. Absolute: `from shop.models import Product`; relative (inside the package only): `from .models import Product`, `from ..x import y`.
**Pitfalls:** circular imports (A imports B imports A) — move shared code to a third module or import inside the function; never name your file like a stdlib module (`math.py`, `json.py`); relative imports fail if you run the file directly — use `python -m shop.report`.

## Java vs Python Snippets

**import styles (task 1)**
```java
import static java.lang.Math.sqrt;
double a = Math.sqrt(16);
double b = sqrt(9);
```
```python
import math
from math import sqrt
import math as m          # alias

a = math.sqrt(16)
b = sqrt(9)
c = m.floor(2.7)
```

**main entry point (tasks 2, 8)**
```java
public class Report {
    public static void main(String[] args) {
        System.out.println(build());
    }
}
```
```python
def main():
    print(build())

if __name__ == "__main__":   # True only when run directly, False when imported
    main()
```

**Package layout (tasks 3-6)**
```java
// src/com/shop/Product.java
package com.shop;
public record Product(String name, double price) {}

// src/com/shop/Cart.java
package com.shop;
import java.util.*;
public class Cart { private final List<Product> items = new ArrayList<>(); }
```
```python
# shop/models.py
from dataclasses import dataclass

@dataclass(frozen=True)          # frozen ~ immutable record
class Product:
    name: str
    price: float

# shop/cart.py
from .models import Product      # relative import: same package
```

**Re-export in `__init__.py` (task 6)**
```java
// callers write: import com.shop.Cart;   (no way to shorten it)
```
```python
# shop/__init__.py
from .models import Product
from .cart import Cart
__all__ = ["Product", "Cart"]

# caller:
from shop import Product, Cart    # instead of shop.models / shop.cart
```

**Visibility via `__all__` (task 7)**
```java
public class Utils {
    public static String format(double d) { return "$" + d; }
    private static double round2(double d) { return Math.round(d * 100) / 100.0; }
}
```
```python
# shop/utils.py
__all__ = ["format_price"]       # what `from shop.utils import *` exports

def _round2(d):                  # convention only: still callable from outside
    return round(d, 2)

def format_price(d):
    return f"${d:.2f}"
```

## Tasks

1. **Import styles** — `import math`, `from math import sqrt`, `import math as m`. Print `math.sqrt(16)`, `sqrt(9)`, `m.floor(2.7)`.
   Expected: `4.0 3.0 2`.
2. **`__name__`** — print `shop.utils.__name__` and `__name__` (in the runner).
   Expected: `shop.utils`, `__main__`.
3. **Model** — implement `Product.with_discount(pct)` in `shop/models.py` (new object, rounded to 2 decimals). `Product("pen", 2.5).with_discount(20)`.
   Expected: `Product(name='pen', price=2.0)`.
4. **Utils** — implement `format_price` and `line_total` in `shop/utils.py`. Print `format_price(2.5)`, `format_price(1234.5)`.
   Expected: `$2.50 $1,234.50`.
5. **Relative imports** — implement `Cart.add`, `total`, `lines` in `shop/cart.py`. Add `pen` 2.5 x4 and `book` 10.0 x1; print `cart.total()` and `format_price(cart.total())`.
   Expected: `20.0 $20.00`.
6. **`__init__.py` re-export** — import `Product`, `Cart`, `format_price` in `shop/__init__.py` and set `__all__`. Print `shop.__all__` and `shop.Product is shop.models.Product`.
   Expected: `['Product', 'Cart', 'format_price']`, `True`.
7. **`__all__` and star import** — set `__all__ = ["format_price", "line_total"]` in `shop/utils.py`. Run `ns = {}; exec("from shop.utils import *", ns)` and print `sorted(k for k in ns if not k.startswith("__"))`; then print `hasattr(shop.utils, "internal_helper")`.
   Expected: `['format_price', 'line_total']`, `True` (`__all__` only affects `import *`).
8. **Report + `-m`** — implement `build_report(cart)` in `shop/report.py` (cart lines, then `TOTAL = ...`). Print `build_report(demo_cart())`, then run `python -m shop` from inside the day folder.
   Expected (both ways):
   ```
   pen x4 = $10.00
   book x1 = $10.00
   TOTAL = $20.00
   ```

## Notes

- Run the package from inside this day's folder (`cd day_19_modules_packages`, then `python -m shop`) so `shop` is importable.
- `python -m shop` was not run against a finished solution; compare with the expected output in the tasks.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_19_modules_packages/day19_tasks.py
cd day_19_modules_packages; python -m shop
```

## Done When
- All tasks run and print the expected values
- `python -m shop` prints the report
- Commit message starts with `day19`
