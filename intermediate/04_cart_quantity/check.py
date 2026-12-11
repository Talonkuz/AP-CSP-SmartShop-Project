"""Восемь сценариев изменения корзины. Запуск: python 04_cart_quantity/check.py."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import sample_products, assert_equal, assert_unchanged, run_checks
import starter as student


def check_change(products, cart, product_id, quantity, success, expected_cart):
    products_before = deepcopy(products)
    cart_before = deepcopy(cart)
    actual = student.set_cart_quantity(products, cart, product_id, quantity)
    assert type(actual) is bool, "Функция должна вернуть True или False."
    assert_equal(actual, success)
    assert_equal(cart, expected_cart)
    assert_unchanged(products, products_before, "каталог и остатки склада")
    if not success:
        assert_unchanged(cart, cart_before, "корзина после отказа")


def case_add_absent_product():
    check_change(sample_products(), [], 1, 2, True, [{"product_id": 1, "quantity": 2}])


def case_replace_quantity_and_repeat_same_value():
    products = sample_products()
    cart = [{"product_id": 1, "quantity": 2}]
    check_change(products, cart, 1, 4, True, [{"product_id": 1, "quantity": 4}])
    check_change(products, cart, 1, 4, True, [{"product_id": 1, "quantity": 4}])


def case_zero_removes_only_selected_row():
    cart = [{"product_id": 1, "quantity": 2}, {"product_id": 3, "quantity": 1}]
    check_change(sample_products(), cart, 1, 0, True, [{"product_id": 3, "quantity": 1}])


def case_zero_for_absent_cart_row_is_false():
    cart = [{"product_id": 1, "quantity": 1}]
    check_change(sample_products(), cart, 6, 0, False, [{"product_id": 1, "quantity": 1}])


def case_stock_boundary_and_unavailable_product():
    products = sample_products()
    cart = [{"product_id": 1, "quantity": 3}]
    check_change(products, cart, 1, 6, False, [{"product_id": 1, "quantity": 3}])
    check_change(products, cart, 1, 5, True, [{"product_id": 1, "quantity": 5}])
    check_change(products, cart, 5, 1, False, [{"product_id": 1, "quantity": 5}])


def case_invalid_quantities_do_not_change_data():
    for quantity in (-1, 1.5, "2", True, False):
        cart = [{"product_id": 1, "quantity": 2}]
        check_change(sample_products(), cart, 1, quantity, False, [{"product_id": 1, "quantity": 2}])


def case_unknown_or_invalid_product_ids():
    for product_id in (999, 0, -1, True, "1", 1.0):
        cart = [{"product_id": 1, "quantity": 2}]
        check_change(sample_products(), cart, product_id, 1, False, [{"product_id": 1, "quantity": 2}])


def case_empty_and_different_catalogs():
    check_change([], [], 1, 1, False, [])
    products = [{"id": 99, "name": "Book", "price": 500, "stock": 2, "category": "Education"}]
    check_change(products, [], 99, 2, True, [{"product_id": 99, "quantity": 2}])


CASES = [
    ("Добавление новой строки", case_add_absent_product),
    ("Замена количества и повтор того же значения", case_replace_quantity_and_repeat_same_value),
    ("Ноль удаляет нужную строку", case_zero_removes_only_selected_row),
    ("Ноль для отсутствующей строки возвращает False", case_zero_for_absent_cart_row_is_false),
    ("Предел склада и товар без остатка", case_stock_boundary_and_unavailable_product),
    ("Отрицательное количество и неверные типы", case_invalid_quantities_do_not_change_data),
    ("Неизвестные и недопустимые ID", case_unknown_or_invalid_product_ids),
    ("Пустой и другой каталог", case_empty_and_different_catalogs),
]


if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
