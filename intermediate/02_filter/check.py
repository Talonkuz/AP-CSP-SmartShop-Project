"""Восемь проверок фильтра. Запуск: python 02_filter/check.py."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import sample_products, assert_equal, assert_unchanged, run_checks
import starter as student


def check_filter(products, minimum, maximum, category, expected):
    before = deepcopy(products)
    expected_before = deepcopy(expected)
    actual = student.filter_products(products, minimum, maximum, category)
    assert_equal(actual, expected_before)
    assert type(actual) is list, "Нужен список товаров."
    assert actual is not products, "Верни новый список, а не сам каталог."
    assert_unchanged(products, before, "каталог")


def case_inclusive_range_and_original_order():
    products = sample_products()
    check_filter(products, 3000, 8000, "Accessories", [products[0], products[5]])


def case_equal_bounds_and_normalized_category():
    products = sample_products()
    check_filter(products, 3000, 3000, "  ACCESSORIES  ", [products[5]])


def case_blank_category_accepts_any_category():
    products = sample_products()
    check_filter(products, 0, 20000, "   ", [products[0], products[1], products[2], products[3], products[5]])


def case_zero_stock_is_excluded():
    check_filter(sample_products(), 15000, 15000, "Electronics", [])


def case_negative_bound_is_rejected():
    check_filter(sample_products(), -1, 8000, "", [])
    check_filter(sample_products(), 0, -1, "", [])


def case_reversed_range_is_rejected():
    check_filter(sample_products(), 8000, 3000, "", [])


def case_empty_catalog():
    check_filter([], 0, 20000, "", [])


def case_category_must_match_completely():
    products = [
        {"id": 20, "name": "Book", "price": 1000, "stock": 2, "category": "Education"},
        {"id": 21, "name": "Book Cover", "price": 1000, "stock": 1, "category": "Education Premium"},
        {"id": 22, "name": "Pen", "price": 1000, "stock": 0, "category": "Education"},
    ]
    check_filter(products, 1000, 1000, " education ", [products[0]])


CASES = [
    ("Обе границы включены, порядок сохранён", case_inclusive_range_and_original_order),
    ("Равные границы, регистр и пробелы категории", case_equal_bounds_and_normalized_category),
    ("Пустая категория разрешает все категории", case_blank_category_accepts_any_category),
    ("Товар без остатка исключён", case_zero_stock_is_excluded),
    ("Отрицательная нижняя или верхняя граница", case_negative_bound_is_rejected),
    ("Нижняя граница больше верхней", case_reversed_range_is_rejected),
    ("Пустой каталог", case_empty_catalog),
    ("Полное совпадение категории в другом каталоге", case_category_must_match_completely),
]


if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
