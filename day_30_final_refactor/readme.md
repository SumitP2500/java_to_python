# Day 30 — Final Refactor (Java → Python)

## Goal
Port a ~70-line Java service to idiomatic, typed Python (dataclass, Enum, custom exception, comprehensions instead of streams) and prove it with pytest, ruff and mypy.

## Files

| File | Purpose |
| :--- | :--- |
| `day30_tasks.py` | Skeleton of the Python port with `TODO` stubs and a step-by-step `__main__`. Fill each `TODO`. |
| `test_day30.py` | pytest tests with the expected values. They fail until your port is correct. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `record Order(int id, ...)` | `@dataclass(frozen=True) class Order:` |
| `enum Status { NEW, PAID }` | `class Status(Enum): NEW = "NEW"` |
| `Status.valueOf("PAID")` | `Status["PAID"]` |
| `extends RuntimeException` | `class InvalidOrderError(Exception)` |
| `throw new X("msg")` | `raise X("msg")` |
| `Optional<Order>` | `Order \| None` |
| `OptionalDouble` | `float \| None` |
| `stream().filter().map().toList()` | list comprehension |
| `mapToDouble(...).sum()` | `sum(o.amount for o in orders)` |
| `findFirst()` | `next((... for ...), None)` |
| `Collectors.groupingBy` | `defaultdict(list)` |
| `Collectors.counting()` | `defaultdict(int)` / `Counter` |
| `TreeMap` | `dict(sorted(d.items()))` |
| `size()` | `__len__` |
| `private final List<Order>` | `self._orders: list[Order]` |

Rules: don't translate line by line. Drop getters, `equals`/`hashCode`/`toString` (the dataclass generates them), `null` checks (use `None` + type hints) and builders.
**Pitfalls:** Java `HashMap` order is undefined, Python dicts keep insertion order — expected outputs below use first-seen order for `by_customer` and `count_by_status`. Float sums can differ in the last digits in general (here the values are exact). `_name` is only a convention, nothing is truly private. The tests fail until you implement the port — that is expected.

## Java vs Python Snippets

**Java source to port (`OrderService.java`)**
```java
import java.util.*;
import java.util.stream.*;

public class OrderService {

    public enum Status { NEW, PAID, SHIPPED, CANCELLED }

    public record Order(int id, String customer, double amount, Status status) {}

    public static class InvalidOrderException extends RuntimeException {
        public InvalidOrderException(String message) {
            super(message);
        }
    }

    private final List<Order> orders = new ArrayList<>();

    public void add(Order order) {
        if (order.customer() == null || order.customer().isBlank()) {
            throw new InvalidOrderException("customer is required");
        }
        if (order.amount() <= 0) {
            throw new InvalidOrderException("amount must be positive: " + order.amount());
        }
        orders.add(order);
    }

    public int size() {
        return orders.size();
    }

    public double total() {
        return orders.stream().mapToDouble(Order::amount).sum();
    }

    public Optional<Order> findById(int id) {
        return orders.stream().filter(o -> o.id() == id).findFirst();
    }

    public Map<String, List<Order>> byCustomer() {
        return orders.stream().collect(Collectors.groupingBy(
                Order::customer, LinkedHashMap::new, Collectors.toList()));
    }

    public Map<String, Double> totalByCustomer() {
        return orders.stream().collect(Collectors.groupingBy(
                Order::customer, TreeMap::new, Collectors.summingDouble(Order::amount)));
    }

    public List<Order> topN(int n) {
        return orders.stream()
                .sorted(Comparator.comparingDouble(Order::amount).reversed())
                .limit(n)
                .toList();
    }

    public Map<Status, Long> countByStatus() {
        return orders.stream().collect(Collectors.groupingBy(
                Order::status, LinkedHashMap::new, Collectors.counting()));
    }

    public OptionalDouble averageFor(String customer) {
        return orders.stream()
                .filter(o -> o.customer().equals(customer))
                .mapToDouble(Order::amount)
                .average();
    }
}
```

**Model + exception (tasks 1, 2)**
```python
class Status(Enum):
    NEW = "NEW"
    PAID = "PAID"
    SHIPPED = "SHIPPED"
    CANCELLED = "CANCELLED"

@dataclass(frozen=True)          # record: immutable, __eq__, __repr__ for free
class Order:
    id: int
    customer: str
    amount: float
    status: Status

class InvalidOrderError(Exception):
    pass

if not order.customer.strip():
    raise InvalidOrderError("customer is required")
```

**Stream sum / findFirst -> Optional (tasks 3, 4)**
```python
def total(self) -> float:
    return sum(o.amount for o in self._orders)

def find_by_id(self, order_id: int) -> Order | None:
    return next((o for o in self._orders if o.id == order_id), None)
```

**groupingBy (tasks 5, 6, 7)**
```python
def by_customer(self) -> dict[str, list[Order]]:
    groups: dict[str, list[Order]] = defaultdict(list)
    for o in self._orders:
        groups[o.customer].append(o)
    return dict(groups)

def total_by_customer(self) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for o in self._orders:
        totals[o.customer] += o.amount
    return dict(sorted(totals.items()))   # TreeMap order
```

**sorted + limit, OptionalDouble (tasks 7, 8)**
```python
def top_n(self, n: int) -> list[Order]:
    return sorted(self._orders, key=lambda o: o.amount, reverse=True)[:n]

def average_for(self, customer: str) -> float | None:
    amounts = [o.amount for o in self._orders if o.customer == customer]
    return sum(amounts) / len(amounts) if amounts else None
```

## Tasks

Sample data (`SAMPLE` in `day30_tasks.py`): `(1, Asha, 120.0, PAID)`, `(2, Ravi, 80.5, NEW)`, `(3, Asha, 45.5, SHIPPED)`, `(4, Meera, 300.0, PAID)`, `(5, Ravi, 19.5, CANCELLED)`.

1. **Model** — `Status` enum and frozen `Order` dataclass. Print `Order(1, "Asha", 120.0, Status.PAID)` and `Status["PAID"] is Status.PAID`.
   Expected: `Order(id=1, customer='Asha', amount=120.0, status=<Status.PAID: 'PAID'>)` and `True`.
2. **Validation** — `InvalidOrderError` + `add()` checks. Try adding `Order(6, "  ", 10.0, NEW)` and `Order(7, "Zed", -5.0, NEW)`.
   Expected: `InvalidOrderError: customer is required` and `InvalidOrderError: amount must be positive: -5.0`.
3. **Add + total** — `load_sample()`, then `len(svc)` and `svc.total()`.
   Expected: `5 565.5`.
4. **Optional lookup** — `find_by_id(3)` and `find_by_id(99)`.
   Expected: `Order(id=3, customer='Asha', amount=45.5, status=<Status.SHIPPED: 'SHIPPED'>)` and `None`.
5. **Totals (TreeMap)** — `total_by_customer()`, keys sorted alphabetically.
   Expected: `{'Asha': 165.5, 'Meera': 300.0, 'Ravi': 100.0}`.
6. **Grouping** — `by_customer()`, printed as customer → list of order ids (first-seen customer order).
   Expected: `{'Asha': [1, 3], 'Ravi': [2, 5], 'Meera': [4]}`.
7. **Top-N + counts** — `top_n(2)` ids, and `count_by_status()` printed by status name (first-seen order).
   Expected: `[4, 1]` and `{'PAID': 2, 'NEW': 1, 'SHIPPED': 1, 'CANCELLED': 1}`.
8. **Average + quality gate** — `average_for("Asha")` and `average_for("Zed")`; then make all checks green.
   Expected: `82.75 None`; `pytest` reports `11 passed`; `ruff check --select E,F --ignore E501 day_30_final_refactor` says `All checks passed!`; `mypy --strict` says `Success: no issues found in 1 source file`.

## Notes

- Install first: `pip install pytest ruff mypy`.
- `test_day30.py` **fails until your port is correct**; target is `11 passed`.
- Use `ruff check --select E,F --ignore E501 ...` because the stub's TODO comments are longer than 88 columns.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_30_final_refactor/day30_tasks.py
pytest day_30_final_refactor/test_day30.py -v
ruff check --select E,F --ignore E501 day_30_final_refactor
mypy --strict day_30_final_refactor/day30_tasks.py
```

## Done When
- All tasks print the expected values and all 11 tests pass
- ruff and `mypy --strict` are clean
- Commit message starts with `day30`
