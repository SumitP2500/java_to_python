"""Day 30 tasks - Final refactor: port the Java OrderService (see readme.md) to typed Python.
Fill in each TODO, run the tasks, then make the tests pass:
    python day_30_final_refactor/day30_tasks.py
    pytest day_30_final_refactor/test_day30.py -v
    ruff check --select E,F --ignore E501 day_30_final_refactor
    mypy --strict day_30_final_refactor/day30_tasks.py
"""
from dataclasses import dataclass
from enum import Enum


# ---------- Domain model ----------

class Status(Enum):
    # TODO: members NEW, PAID, SHIPPED, CANCELLED (value = the same string, e.g. PAID = "PAID")
    pass


@dataclass(frozen=True)
class Order:
    # TODO: fields id: int, customer: str, amount: float, status: Status
    pass


class InvalidOrderError(Exception):
    """Python naming convention: exceptions end with 'Error'."""


# ---------- Service ----------

class OrderService:
    def __init__(self) -> None:
        # TODO: self._orders: list[Order] = []
        pass

    def add(self, order: Order) -> None:
        # TODO: blank/whitespace customer -> raise InvalidOrderError("customer is required")
        # TODO: amount <= 0 -> raise InvalidOrderError(f"amount must be positive: {order.amount}")
        # TODO: otherwise append
        pass

    def __len__(self) -> int:
        # TODO: number of orders
        pass

    def total(self) -> float:
        # TODO: sum of all amounts (generator expression, not a loop with +=)
        pass

    def find_by_id(self, order_id: int) -> Order | None:
        # TODO: first order with that id, else None   (hint: next(..., None))
        pass

    def by_customer(self) -> dict[str, list[Order]]:
        # TODO: group orders by customer, keeping first-seen customer order (hint: defaultdict(list))
        pass

    def total_by_customer(self) -> dict[str, float]:
        # TODO: customer -> sum of amounts, keys sorted alphabetically (Java TreeMap)
        pass

    def top_n(self, n: int) -> list[Order]:
        # TODO: n largest orders by amount, biggest first (sorted(..., key=..., reverse=True)[:n])
        pass

    def count_by_status(self) -> dict[Status, int]:
        # TODO: Status -> number of orders (hint: defaultdict(int) or collections.Counter)
        pass

    def average_for(self, customer: str) -> float | None:
        # TODO: mean amount for that customer, or None when they have no orders (Java OptionalDouble)
        pass


# ---------- Sample data ----------

SAMPLE = [
    (1, "Asha", 120.0, "PAID"),
    (2, "Ravi", 80.5, "NEW"),
    (3, "Asha", 45.5, "SHIPPED"),
    (4, "Meera", 300.0, "PAID"),
    (5, "Ravi", 19.5, "CANCELLED"),
]


def load_sample() -> OrderService:
    svc = OrderService()
    for oid, customer, amount, status in SAMPLE:
        svc.add(Order(oid, customer, amount, Status[status]))
    return svc


# ---------- Steps (each prints the value shown in readme.md) ----------

def task1_model():
    # TODO: print(Order(1, "Asha", 120.0, Status.PAID))
    # TODO: print(Status["PAID"] is Status.PAID)
    # Expected: Order(id=1, customer='Asha', amount=120.0, status=<Status.PAID: 'PAID'>) | True
    pass


def task2_validation():
    # TODO: for each bad order try svc.add(...) except InvalidOrderError as e: print("InvalidOrderError:", e)
    #   Order(6, "  ", 10.0, Status.NEW)   Order(7, "Zed", -5.0, Status.NEW)
    # Expected: InvalidOrderError: customer is required
    #           InvalidOrderError: amount must be positive: -5.0
    pass


def task3_add_total():
    # TODO: svc = load_sample(); print(len(svc), svc.total())
    # Expected: 5 565.5
    pass


def task4_find_optional():
    # TODO: print(svc.find_by_id(3)); print(svc.find_by_id(99))
    # Expected: Order(id=3, customer='Asha', amount=45.5, status=<Status.SHIPPED: 'SHIPPED'>) | None
    pass


def task5_total_by_customer():
    # TODO: print(svc.total_by_customer())
    # Expected: {'Asha': 165.5, 'Meera': 300.0, 'Ravi': 100.0}
    pass


def task6_group_by_customer():
    # TODO: print({name: [o.id for o in orders] for name, orders in svc.by_customer().items()})
    # Expected: {'Asha': [1, 3], 'Ravi': [2, 5], 'Meera': [4]}
    pass


def task7_top_and_status():
    # TODO: print([o.id for o in svc.top_n(2)])
    # TODO: print({s.name: n for s, n in svc.count_by_status().items()})
    # Expected: [4, 1] | {'PAID': 2, 'NEW': 1, 'SHIPPED': 1, 'CANCELLED': 1}
    pass


def task8_average_and_quality():
    # TODO: print(svc.average_for("Asha"), svc.average_for("Zed"))
    # Expected: 82.75 None
    # TODO: then run pytest, ruff check --select E,F --ignore E501 and mypy --strict until all are green
    pass


if __name__ == "__main__":
    for task in (task1_model, task2_validation, task3_add_total, task4_find_optional,
                 task5_total_by_customer, task6_group_by_customer, task7_top_and_status,
                 task8_average_and_quality):
        print(f"--- {task.__name__} ---")
        task()
