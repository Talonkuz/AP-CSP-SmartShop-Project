"""Восемь проверок плана пополнения без изменения склада."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import sample_products, assert_equal, assert_unchanged, run_checks
import starter as student


def case_sample():
    assert_equal(student.restock_plan(sample_products(), 5), [
        {"product_id": 5, "name": "Headphones", "to_order": 5},
        {"product_id": 4, "name": "Backpack", "to_order": 3},
        {"product_id": 2, "name": "Keyboard", "to_order": 2},
    ])


def case_empty():
    assert_equal(student.restock_plan([], 5), [])


def case_zero():
    assert_equal(student.restock_plan(sample_products(), 0), [])


def case_negative():
    assert_equal(student.restock_plan(sample_products(), -3), [])


def case_equal_stock():
    assert_equal(student.restock_plan(sample_products(), 2), [
        {"product_id": 5, "name": "Headphones", "to_order": 2},
    ])


def case_ties():
    products = [
        {"id": 11, "name": "A", "price": 100, "stock": 2, "category": "Other"},
        {"id": 12, "name": "B", "price": 200, "stock": 0, "category": "Other"},
        {"id": 13, "name": "C", "price": 300, "stock": 2, "category": "Other"},
    ]
    before = deepcopy(products)
    assert_equal(student.restock_plan(products, 5), [
        {"product_id": 12, "name": "B", "to_order": 5},
        {"product_id": 11, "name": "A", "to_order": 3},
        {"product_id": 13, "name": "C", "to_order": 3},
    ])
    assert_unchanged(products, before, "каталог с равными потребностями")


def case_sufficient():
    products = [
        {"id": 21, "name": "A", "price": 100, "stock": 5, "category": "Other"},
        {"id": 22, "name": "B", "price": 200, "stock": 9, "category": "Other"},
    ]
    assert_equal(student.restock_plan(products, 5), [])


def case_no_changes_and_snapshot():
    products = sample_products()
    before = deepcopy(products)
    plan = student.restock_plan(products, 5)
    assert_unchanged(products, before, "каталог и остатки")
    products[4]["name"] = "New name"
    products[4]["stock"] = 99
    assert_equal(plan, [
        {"product_id": 5, "name": "Headphones", "to_order": 5},
        {"product_id": 4, "name": "Backpack", "to_order": 3},
        {"product_id": 2, "name": "Keyboard", "to_order": 2},
    ])


CASES = [
    ("План до остатка 5", case_sample),
    ("Пустой каталог", case_empty),
    ("Нулевая цель", case_zero),
    ("Отрицательная цель", case_negative),
    ("Товар ровно на цели не включается", case_equal_stock),
    ("Порядок при одинаковой потребности", case_ties),
    ("Пополнение не требуется", case_sufficient),
    ("Каталог неизменен, строки плана независимы", case_no_changes_and_snapshot),
]


if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
