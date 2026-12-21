"""Day 19 tasks - Modules & Packages. Fill in each TODO (here AND inside shop/*.py), then run:
    python day_19_modules_packages/day19_tasks.py
Also try, from inside day_19_modules_packages/:   python -m shop
"""
import math
import math as m
from math import sqrt

import shop
import shop.utils
from shop.cart import Cart
from shop.models import Product
from shop.report import build_report, demo_cart
from shop.utils import format_price


# ---------- Warm-ups ----------

def task1_import_styles():
    # TODO: print math.sqrt(16), sqrt(9), m.floor(2.7)
    # Expected: 4.0 3.0 2
    pass


def task2_dunder_name():
    # TODO: print(shop.utils.__name__) and print(__name__)
    # Expected: shop.utils | __main__
    pass


def task3_models():
    # TODO: implement Product.with_discount in shop/models.py, then print Product("pen", 2.5).with_discount(20)
    # Expected: Product(name='pen', price=2.0)
    pass


def task4_utils():
    # TODO: implement format_price in shop/utils.py, then print format_price(2.5), format_price(1234.5)
    # Expected: $2.50 $1,234.50
    pass


# ---------- Deeper problems ----------

def task5_cart_relative_imports():
    # TODO: implement Cart in shop/cart.py (it already uses `from .models import ...`)
    # TODO: cart = Cart(); cart.add(Product("pen", 2.5), 4); cart.add(Product("book", 10.0))
    #       print cart.total(), format_price(cart.total())
    # Expected: 20.0 $20.00
    pass


def task6_init_reexport():
    # TODO: fill in shop/__init__.py (re-exports + __all__), then:
    #       print shop.__all__ and print(shop.Product is shop.models.Product)
    # Expected: ['Product', 'Cart', 'format_price'] | True
    pass


def task7_all_and_star_import():
    # TODO: set __all__ in shop/utils.py, then run a star import in a throwaway namespace:
    #       ns = {}; exec("from shop.utils import *", ns)
    #       print(sorted(k for k in ns if not k.startswith("__")))
    # Expected: ['format_price', 'line_total']
    # Then print(hasattr(shop.utils, "internal_helper"))  -> True (__all__ only affects `import *`)
    pass


def task8_report_and_main():
    # TODO: implement build_report in shop/report.py, then print(build_report(demo_cart()))
    # Expected:
    #   pen x4 = $10.00
    #   book x1 = $10.00
    #   TOTAL = $20.00
    # Also run `python -m shop` from inside this folder -> prints the same report.
    pass


if __name__ == "__main__":
    for task in (task1_import_styles, task2_dunder_name, task3_models, task4_utils,
                 task5_cart_relative_imports, task6_init_reexport,
                 task7_all_and_star_import, task8_report_and_main):
        print(f"--- {task.__name__} ---")
        task()
