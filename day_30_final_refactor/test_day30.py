"""Day 30 tests. They FAIL until you finish day30_tasks.py - that is the point.
Run from the repo root:
    pytest day_30_final_refactor/test_day30.py -v
(install once: pip install pytest)
"""
import pytest

from day30_tasks import InvalidOrderError, Order, OrderService, Status, load_sample


def test_order_is_frozen_dataclass():
    o = Order(1, "Asha", 120.0, Status.PAID)
    assert o.customer == "Asha"
    with pytest.raises(Exception):  # FrozenInstanceError
        o.amount = 1.0  # type: ignore[misc]


def test_status_lookup_by_name():
    assert Status["PAID"] is Status.PAID
    assert Status.PAID.name == "PAID"


def test_blank_customer_rejected():
    svc = OrderService()
    with pytest.raises(InvalidOrderError, match="customer is required"):
        svc.add(Order(6, "  ", 10.0, Status.NEW))


def test_non_positive_amount_rejected():
    svc = OrderService()
    with pytest.raises(InvalidOrderError, match="amount must be positive: -5.0"):
        svc.add(Order(7, "Zed", -5.0, Status.NEW))


def test_add_and_total():
    svc = load_sample()
    assert len(svc) == 5
    assert svc.total() == 565.5


def test_find_by_id():
    svc = load_sample()
    found = svc.find_by_id(3)
    assert found is not None and found.customer == "Asha"
    assert svc.find_by_id(99) is None


def test_total_by_customer():
    assert load_sample().total_by_customer() == {
        "Asha": 165.5,
        "Meera": 300.0,
        "Ravi": 100.0,
    }


def test_by_customer_groups_ids():
    groups = load_sample().by_customer()
    assert {k: [o.id for o in v] for k, v in groups.items()} == {
        "Asha": [1, 3],
        "Ravi": [2, 5],
        "Meera": [4],
    }


def test_top_n():
    assert [o.id for o in load_sample().top_n(2)] == [4, 1]


def test_count_by_status():
    counts = load_sample().count_by_status()
    assert counts[Status.PAID] == 2
    assert counts[Status.NEW] == 1
    assert counts[Status.SHIPPED] == 1
    assert counts[Status.CANCELLED] == 1


def test_average_for():
    svc = load_sample()
    assert svc.average_for("Asha") == 82.75
    assert svc.average_for("Zed") is None
