"""Семь поведенческих проверок задания 9; готового решения здесь нет."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import sample_orders, assert_equal, assert_unchanged, run_checks
import starter as student


def case_sample():
    assert_equal(student.sales_summary(sample_orders()), {
        "completed_count": 3, "revenue": 40000,
        "discount_total": 3500, "average_order": 13333.33,
    })


def case_empty():
    assert_equal(student.sales_summary([]), {
        "completed_count": 0, "revenue": 0,
        "discount_total": 0, "average_order": 0,
    })


def case_not_completed():
    orders = [
        {"order_id": 1, "status": "Cancelled", "total": 900, "discount": 90},
        {"order_id": 2, "status": "Pending", "total": 800, "discount": 80},
    ]
    assert_equal(student.sales_summary(orders), {
        "completed_count": 0, "revenue": 0,
        "discount_total": 0, "average_order": 0,
    })


def case_exact_status():
    orders = [
        {"order_id": 1, "status": "completed", "total": 900, "discount": 90},
        {"order_id": 2, "status": "COMPLETED", "total": 800, "discount": 80},
        {"order_id": 3, "status": "Completed", "total": 100, "discount": 10},
    ]
    assert_equal(student.sales_summary(orders), {
        "completed_count": 1, "revenue": 100,
        "discount_total": 10, "average_order": 100,
    })


def case_one_order():
    orders = [{"order_id": 7, "status": "Completed", "total": 1250, "discount": 250}]
    assert_equal(student.sales_summary(orders), {
        "completed_count": 1, "revenue": 1250,
        "discount_total": 250, "average_order": 1250,
    })


def case_decimal_money():
    orders = [
        {"order_id": 8, "status": "Completed", "total": 10.12, "discount": 0.1},
        {"order_id": 9, "status": "Completed", "total": 20.18, "discount": 0.2},
    ]
    assert_equal(student.sales_summary(orders), {
        "completed_count": 2, "revenue": 30.30,
        "discount_total": 0.30, "average_order": 15.15,
    })


def case_no_changes():
    orders = sample_orders()
    before = deepcopy(orders)
    first = student.sales_summary(orders)
    second = student.sales_summary(orders)
    assert_unchanged(orders, before, "заказы")
    assert_equal(first, second)
    assert_equal(first, {
        "completed_count": 3, "revenue": 40000,
        "discount_total": 3500, "average_order": 13333.33,
    })


CASES = [
    ("Четыре исходных заказа", case_sample),
    ("Пустой список заказов", case_empty),
    ("Нет завершённых заказов", case_not_completed),
    ("Статус сравнивается точно", case_exact_status),
    ("Один завершённый заказ", case_one_order),
    ("Денежные итоги с дробной частью", case_decimal_money),
    ("Исходные заказы не изменяются", case_no_changes),
]


if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
