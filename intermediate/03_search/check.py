"""Восемь проверок поиска всех слов. Запуск: python 03_search/check.py."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import sample_products, assert_equal, assert_unchanged, run_checks
import starter as student


def check_search(products, query, expected):
    before = deepcopy(products)
    expected_before = deepcopy(expected)
    actual = student.search_all_words(products, query)
    assert_equal(actual, expected_before)
    assert type(actual) is list, "Нужен список товаров."
    assert actual is not products, "Результат должен быть новым списком."
    assert_unchanged(products, before, "каталог")


def case_name_and_category_words():
    products = sample_products()
    check_search(products, "usb accessories", [products[5]])


def case_query_word_order_does_not_matter():
    products = sample_products()
    check_search(products, "education note", [products[2]])


def case_case_spaces_and_zero_stock():
    products = sample_products()
    check_search(products, "  HEAD  ELECTRONICS  ", [products[4]])


def case_every_word_must_match_the_same_product():
    check_search(sample_products(), "mouse education", [])


def case_whitespace_only_query():
    check_search(sample_products(), "  \t\n  ", [])


def case_multiple_results_keep_original_order():
    products = sample_products()
    check_search(products, "accessories", [products[0], products[1], products[5]])


def case_empty_catalog():
    check_search([], "mouse", [])


def case_changed_name_is_read_from_argument():
    products = sample_products()
    products[0]["name"] = "Mouse Pad"
    check_search(products, "pad mouse", [products[0]])


CASES = [
    ("Одно слово в названии, другое в категории", case_name_and_category_words),
    ("Обратный порядок слов запроса", case_query_word_order_does_not_matter),
    ("Регистр, лишние пробелы и нулевой остаток", case_case_spaces_and_zero_stock),
    ("Все слова должны подходить одному товару", case_every_word_must_match_the_same_product),
    ("Запрос из пробельных символов", case_whitespace_only_query),
    ("Несколько результатов в порядке каталога", case_multiple_results_keep_original_order),
    ("Пустой каталог", case_empty_catalog),
    ("Новое название в переданном каталоге", case_changed_name_is_read_from_argument),
]


if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
