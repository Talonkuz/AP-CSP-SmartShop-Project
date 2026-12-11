"""Открытые проверки задания 8."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import assert_equal, assert_unchanged, run_checks, sample_products
import starter as student


def budget_15000():
    assert_equal(student.build_budget_basket(sample_products(), 15000), {
        "items": [
            {"product_id": 3, "name": "Notebook", "price": 2500},
            {"product_id": 6, "name": "USB Cable", "price": 3000},
            {"product_id": 1, "name": "Mouse", "price": 8000},
        ],
        "total": 13500, "remaining": 1500,
    })


def budget_26000():
    assert_equal(student.build_budget_basket(sample_products(), 26000), {
        "items": [
            {"product_id": 3, "name": "Notebook", "price": 2500},
            {"product_id": 6, "name": "USB Cable", "price": 3000},
            {"product_id": 1, "name": "Mouse", "price": 8000},
            {"product_id": 2, "name": "Keyboard", "price": 12000},
        ],
        "total": 25500, "remaining": 500,
    })


def empty_zero_negative():
    assert_equal(student.build_budget_basket([], 5000),
                 {"items": [], "total": 0, "remaining": 5000})
    assert_equal(student.build_budget_basket(sample_products(), 0),
                 {"items": [], "total": 0, "remaining": 0})
    result = student.build_budget_basket(sample_products(), -1)
    if result is not None:
        raise AssertionError(f"Для отрицательного бюджета ожидался None, получено {result!r}")


def exact_and_insufficient():
    assert_equal(student.build_budget_basket(sample_products(), 2500), {
        "items": [{"product_id": 3, "name": "Notebook", "price": 2500}],
        "total": 2500, "remaining": 0,
    })
    assert_equal(student.build_budget_basket(sample_products(), 2499),
                 {"items": [], "total": 0, "remaining": 2499})


def out_of_stock_is_excluded():
    catalog = [
        {"id": 20, "name": "Unavailable", "price": 1, "stock": 0, "category": "Test"},
        {"id": 21, "name": "Available", "price": 400, "stock": 9, "category": "Test"},
    ]
    assert_equal(student.build_budget_basket(catalog, 1000), {
        "items": [{"product_id": 21, "name": "Available", "price": 400}],
        "total": 400, "remaining": 600,
    })


def catalog_is_unchanged():
    catalog = sample_products()
    before = deepcopy(catalog)
    result = student.build_budget_basket(catalog, 50000)
    assert_equal([item["product_id"] for item in result["items"]], [3, 6, 1, 2, 4])
    assert_equal(result["total"], 45500)
    assert_equal(result["remaining"], 4500)
    assert_unchanged(catalog, before, "порядок каталога и остатки")


def equal_prices_keep_order():
    catalog = [
        {"id": 9, "name": "First", "price": 100, "stock": 1, "category": "Test"},
        {"id": 3, "name": "Second", "price": 100, "stock": 1, "category": "Test"},
        {"id": 7, "name": "Third", "price": 100, "stock": 1, "category": "Test"},
    ]
    assert_equal(student.build_budget_basket(catalog, 200), {
        "items": [
            {"product_id": 9, "name": "First", "price": 100},
            {"product_id": 3, "name": "Second", "price": 100},
        ],
        "total": 200, "remaining": 0,
    })


def snapshot_items():
    catalog = sample_products()
    result = student.build_budget_basket(catalog, 15000)
    before = deepcopy(result)
    catalog[2]["name"] = "Changed"
    catalog[2]["price"] = 1
    catalog.clear()
    assert_unchanged(result, before, "сформированный список покупок")


CASES = [
    ("Бюджет 15000", budget_15000),
    ("Бюджет 26000", budget_26000),
    ("Пустой каталог, нулевой и отрицательный бюджет", empty_zero_negative),
    ("Ровно хватает и не хватает одной единицы", exact_and_insufficient),
    ("Нулевой остаток и одна штука каждого товара", out_of_stock_is_excluded),
    ("Каталог и склад не изменяются", catalog_is_unchanged),
    ("Одинаковые цены сохраняют исходный порядок", equal_prices_keep_order),
    ("Покупки хранят независимые данные", snapshot_items),
]

if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
