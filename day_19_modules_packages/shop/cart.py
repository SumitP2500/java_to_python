"""Shopping cart. Task 5 - uses RELATIVE imports (same package)."""
from .models import Product
from .utils import format_price, line_total


class Cart:
    def __init__(self) -> None:
        self.items: list[tuple[Product, int]] = []

    def add(self, product: Product, qty: int = 1) -> None:
        # TODO: append (product, qty) to self.items
        pass

    def total(self) -> float:
        # TODO: sum of line_total(product.price, qty) over all items, rounded to 2 decimals
        pass

    def lines(self) -> list[str]:
        # TODO: one string per item: "pen x4 = $10.00" (use format_price + line_total)
        pass
