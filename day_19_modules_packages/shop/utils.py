"""Helpers. Tasks 4 and 7."""

# TODO (task 7): after implementing everything, set
#   __all__ = ["format_price", "line_total"]
# so `from shop.utils import *` exports ONLY those two names.


def _round2(value: float) -> float:
    return round(value, 2)  # leading underscore = "private" by convention


def internal_helper() -> str:
    return "not part of the public API"


def format_price(amount: float) -> str:
    # TODO: return e.g. "$2.50" and "$1,234.50"   (hint: f"${amount:,.2f}")
    pass


def line_total(price: float, qty: int) -> float:
    # TODO: return price * qty rounded to 2 decimals (use _round2)
    pass
