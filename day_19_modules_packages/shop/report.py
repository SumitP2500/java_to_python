"""Report builder. Task 8."""
from .cart import Cart
from .models import Product
from .utils import format_price


def build_report(cart: Cart) -> str:
    # TODO: return the cart lines joined by "\n", then a final line f"TOTAL = {format_price(cart.total())}"
    pass


def demo_cart() -> Cart:
    cart = Cart()
    cart.add(Product("pen", 2.5), 4)
    cart.add(Product("book", 10.0))
    return cart


def main() -> None:
    print(build_report(demo_cart()))


if __name__ == "__main__":
    main()
