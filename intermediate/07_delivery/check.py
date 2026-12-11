"""Открытые проверки задания 7."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import assert_equal, run_checks
import starter as student


def basic_zones():
    for zone, expected in [("city", 1500), ("suburb", 2500), ("remote", 5000)]:
        assert_equal(student.delivery_cost(10000, zone, False), expected)


def free_base_boundary():
    for subtotal, zone, expected in [
        (29999, "city", 1500), (30000, "city", 0),
        (29999, "suburb", 2500), (30000, "suburb", 0),
    ]:
        assert_equal(student.delivery_cost(subtotal, zone, False), expected)


def remote_stays_paid():
    assert_equal(student.delivery_cost(30000, "remote", False), 5000)
    assert_equal(student.delivery_cost(100000, "remote", False), 5000)


def express_surcharge():
    for subtotal, zone, expected in [
        (10000, "city", 2500), (10000, "suburb", 3500), (10000, "remote", 6000),
        (30000, "city", 1000), (30000, "suburb", 1000), (30000, "remote", 6000),
    ]:
        assert_equal(student.delivery_cost(subtotal, zone, True), expected)


def empty_order():
    for zone in ("city", "suburb", "remote"):
        for express in (False, True):
            assert_equal(student.delivery_cost(0, zone, express), 0)


def invalid_inputs():
    for subtotal, zone in [(-1, "city"), (-500, "remote"), (10000, "moon"), (0, "moon")]:
        result = student.delivery_cost(subtotal, zone, False)
        if result is not None:
            raise AssertionError(f"Для ({subtotal}, {zone!r}) ожидался None, получено {result!r}")


def normalized_zone():
    assert_equal(student.delivery_cost(10000, "  CiTy  ", False), 1500)
    assert_equal(student.delivery_cost(30000, " SUBURB ", True), 1000)
    assert_equal(student.delivery_cost(10000, "REMOTE", True), 6000)


def result_is_number():
    for subtotal, zone, express, expected in [
        (1, "city", False, 1500),
        (30001, "suburb", False, 0),
        (0, "remote", True, 0),
    ]:
        result = student.delivery_cost(subtotal, zone, express)
        if type(result) is not int:
            raise AssertionError(f"Доставка должна быть целым числом, получено {result!r}")
        assert_equal(result, expected)


CASES = [
    ("Базовая стоимость трёх зон", basic_zones),
    ("Граница бесплатной доставки", free_base_boundary),
    ("Удалённая зона остаётся платной", remote_stays_paid),
    ("Срочная надбавка", express_surcharge),
    ("Пустой заказ без надбавки", empty_order),
    ("Неверная зона и отрицательная сумма", invalid_inputs),
    ("Регистр и пробелы зоны", normalized_zone),
    ("Функция возвращает целое число", result_is_number),
]

if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
