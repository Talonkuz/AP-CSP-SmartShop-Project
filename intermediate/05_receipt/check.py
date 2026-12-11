"""Открытые проверки задания 5. Запускать из папки intermediate."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import assert_equal, assert_unchanged, run_checks, sample_products
import starter as student


def standard_receipt():
    result = student.make_receipt(sample_products(), [
        {"product_id": 1, "quantity": 2}, {"product_id": 3, "quantity": 3}
    ])
    assert_equal(result, {
        "lines": [
            {"product_id": 1, "name": "Mouse", "unit_price": 8000, "quantity": 2, "line_total": 16000},
            {"product_id": 3, "name": "Notebook", "unit_price": 2500, "quantity": 3, "line_total": 7500},
        ],
        "subtotal": 23500, "item_count": 5,
    })


def empty_cart():
    assert_equal(student.make_receipt(sample_products(), []),
                 {"lines": [], "subtotal": 0, "item_count": 0})


def last_product():
    assert_equal(student.make_receipt(sample_products(), [{"product_id": 6, "quantity": 4}]), {
        "lines": [
            {"product_id": 6, "name": "USB Cable", "unit_price": 3000, "quantity": 4, "line_total": 12000}
        ],
        "subtotal": 12000, "item_count": 4,
    })


def cart_order():
    result = student.make_receipt(sample_products(), [
        {"product_id": 3, "quantity": 2}, {"product_id": 1, "quantity": 1}
    ])
    assert_equal([line["product_id"] for line in result["lines"]], [3, 1])
    assert_equal(result["subtotal"], 13000)
    assert_equal(result["item_count"], 3)


def another_catalog():
    catalog = [{"id": 101, "name": "Sticker", "price": 37, "stock": 20, "category": "Art"}]
    assert_equal(student.make_receipt(catalog, [{"product_id": 101, "quantity": 7}]), {
        "lines": [
            {"product_id": 101, "name": "Sticker", "unit_price": 37, "quantity": 7, "line_total": 259}
        ],
        "subtotal": 259, "item_count": 7,
    })


def input_is_unchanged():
    catalog = sample_products()
    cart = [{"product_id": 2, "quantity": 2}]
    before = deepcopy((catalog, cart))
    student.make_receipt(catalog, cart)
    assert_unchanged((catalog, cart), before, "каталог и корзина")


def saved_snapshot():
    catalog = sample_products()
    cart = [{"product_id": 1, "quantity": 2}]
    receipt = student.make_receipt(catalog, cart)
    original = deepcopy(receipt)
    catalog[0]["name"] = "Changed"
    catalog[0]["price"] = 1
    cart[0]["quantity"] = 99
    cart.clear()
    assert_unchanged(receipt, original, "сформированный чек")


def independent_calls():
    first = student.make_receipt(sample_products(), [])
    first["lines"].append({"temporary": True})
    first["subtotal"] = 999
    assert_equal(student.make_receipt(sample_products(), []),
                 {"lines": [], "subtotal": 0, "item_count": 0})


CASES = [
    ("Две строки и пять единиц товара", standard_receipt),
    ("Пустая корзина", empty_cart),
    ("Товар в конце каталога", last_product),
    ("Порядок строк корзины", cart_order),
    ("Другие ID и цены", another_catalog),
    ("Исходные данные не изменяются", input_is_unchanged),
    ("Чек сохраняет данные покупки", saved_snapshot),
    ("Два вызова создают независимые чеки", independent_calls),
]

if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
