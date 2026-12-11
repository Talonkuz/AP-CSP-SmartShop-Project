"""Семь поведенческих проверок сравнения цен."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import sample_products, assert_equal, assert_unchanged, run_checks
import starter as student


def example_catalogs():
    old = sample_products()[:3]
    new = [
        {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
        {"id": 1, "name": "Mouse", "price": 7200, "stock": 5, "category": "Accessories"},
        {"id": 4, "name": "Backpack", "price": 20000, "stock": 2, "category": "Education"},
        {"id": 3, "name": "Notebook", "price": 3000, "stock": 10, "category": "Education"},
    ]
    return old, new


def case_sample():
    old, new = example_catalogs()
    assert_equal(student.compare_prices(old, new), [
        {"product_id": 1, "name": "Mouse", "old_price": 8000,
         "new_price": 7200, "change": -800, "percent": -10.0},
        {"product_id": 3, "name": "Notebook", "old_price": 2500,
         "new_price": 3000, "change": 500, "percent": 20.0},
    ])


def case_empty():
    assert_equal(student.compare_prices([], []), [])


def case_added_and_removed():
    products = sample_products()
    assert_equal(student.compare_prices([products[0]], [products[3]]), [])


def case_only_name_changed():
    old = [sample_products()[0]]
    new = deepcopy(old)
    new[0]["name"] = "New Mouse Name"
    assert_equal(student.compare_prices(old, new), [])


def case_new_order_and_names():
    products = sample_products()
    old = [products[0], products[2]]
    new = [
        {"id": 3, "name": "Notebook Plus", "price": 2750, "stock": 10, "category": "Education"},
        {"id": 1, "name": "Mouse Lite", "price": 4000, "stock": 5, "category": "Accessories"},
    ]
    assert_equal(student.compare_prices(old, new), [
        {"product_id": 3, "name": "Notebook Plus", "old_price": 2500,
         "new_price": 2750, "change": 250, "percent": 10.0},
        {"product_id": 1, "name": "Mouse Lite", "old_price": 8000,
         "new_price": 4000, "change": -4000, "percent": -50.0},
    ])


def case_rounding():
    old = [
        {"id": 11, "name": "A", "price": 3, "stock": 1, "category": "Other"},
        {"id": 12, "name": "B", "price": 6, "stock": 1, "category": "Other"},
    ]
    new = [
        {"id": 11, "name": "A", "price": 4, "stock": 1, "category": "Other"},
        {"id": 12, "name": "B", "price": 5, "stock": 1, "category": "Other"},
    ]
    assert_equal(student.compare_prices(old, new), [
        {"product_id": 11, "name": "A", "old_price": 3,
         "new_price": 4, "change": 1, "percent": 33.33},
        {"product_id": 12, "name": "B", "old_price": 6,
         "new_price": 5, "change": -1, "percent": -16.67},
    ])


def case_no_changes_and_snapshot():
    old, new = example_catalogs()
    before_old, before_new = deepcopy(old), deepcopy(new)
    result = student.compare_prices(old, new)
    assert_unchanged(old, before_old, "старый каталог")
    assert_unchanged(new, before_new, "новый каталог")
    old[0]["price"] = 99999
    new[1]["name"] = "Changed later"
    new[1]["price"] = 1
    assert_equal(result, [
        {"product_id": 1, "name": "Mouse", "old_price": 8000,
         "new_price": 7200, "change": -800, "percent": -10.0},
        {"product_id": 3, "name": "Notebook", "old_price": 2500,
         "new_price": 3000, "change": 500, "percent": 20.0},
    ])


CASES = [
    ("Подорожание и удешевление в примере", case_sample),
    ("Два пустых каталога", case_empty),
    ("Новые и удалённые товары пропускаются", case_added_and_removed),
    ("Одно переименование без изменения цены", case_only_name_changed),
    ("Порядок и названия из нового каталога", case_new_order_and_names),
    ("Проценты округляются до двух знаков", case_rounding),
    ("Каталоги неизменны, результат независим", case_no_changes_and_snapshot),
]


if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
