"""Data models. Task 3."""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Product:
    name: str
    price: float

    def with_discount(self, pct: float) -> "Product":
        # TODO: return a NEW Product with price reduced by pct percent, rounded to 2 decimals
        #       Hint: replace(self, price=round(self.price * (1 - pct / 100), 2))
        pass
