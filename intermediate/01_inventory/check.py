"""Шесть проверок сводки склада. Запуск: python 01_inventory/check.py."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import sample_products, assert_equal, assert_unchanged, run_checks
import starter as student


def check_summary(products, expected):
    before = deepcopy(products)
    actual = student.inventory_summary(products)
    assert_equal(actual, expected)
    assert all(type(value) is int for value in actual.values()), "Итоги должны быть целыми числами."
    assert_unchanged(products, before, "каталог")


def case_full_catalog():
    check_summary(sample_products(), {
        "product_count": 6, "available_count": 5,
        "total_units": 28, "inventory_value": 165000,
    })


def case_empty_catalog():
    check_summary([], {
        "product_count": 0, "available_count": 0,
        "total_units": 0, "inventory_value": 0,
    })


def case_one_available_product():
    check_summary([sample_products()[2]], {
        "product_count": 1, "available_count": 1,
        "total_units": 10, "inventory_value": 25000,
    })


def case_one_unavailable_product():
    check_summary([sample_products()[4]], {
        "product_count": 1, "available_count": 0,
        "total_units": 0, "inventory_value": 0,
    })


def case_all_stock_is_zero():
    products = sample_products()[:2]
    products[0]["stock"] = 0
    products[1]["stock"] = 0
    check_summary(products, {
        "product_count": 2, "available_count": 0,
        "total_units": 0, "inventory_value": 0,
    })


def case_different_catalog():
    products = [
        {"id": 11, "name": "Cup", "price": 700, "stock": 2, "category": "Other"},
        {"id": 12, "name": "Folder", "price": 300, "stock": 4, "category": "Other"},
    ]
    check_summary(products, {
        "product_count": 2, "available_count": 2,
        "total_units": 6, "inventory_value": 2600,
    })


CASES = [
    ("Готовый каталог: четыре правильных итога", case_full_catalog),
    ("Пустой каталог: четыре нуля", case_empty_catalog),
    ("Один доступный товар с несколькими единицами", case_one_available_product),
    ("Один товар с нулевым остатком", case_one_unavailable_product),
    ("Все товары закончились", case_all_stock_is_zero),
    ("Другие цены, остатки и ID", case_different_catalog),
]


if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
