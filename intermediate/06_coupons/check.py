"""Открытые проверки задания 6. Все суммы указаны явно."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import assert_equal, run_checks
import starter as student


def zero_subtotal():
    assert_equal(student.calculate_offer(0, "", True),
                 {"percent": 0, "discount": 0, "total_after_discount": 0})


def automatic_boundaries():
    cases = [
        (19999, 0, 0, 19999),
        (20000, 5, 1000, 19000),
        (49999, 5, 2499.95, 47499.05),
        (50000, 10, 5000, 45000),
        (99999, 10, 9999.9, 89999.1),
        (100000, 15, 15000, 85000),
    ]
    for subtotal, percent, discount, total in cases:
        assert_equal(student.calculate_offer(subtotal, "", False),
                     {"percent": percent, "discount": discount, "total_after_discount": total})


def student_threshold():
    assert_equal(student.calculate_offer(9999, "STUDENT10", False),
                 {"percent": 0, "discount": 0, "total_after_discount": 9999})
    assert_equal(student.calculate_offer(10000, "STUDENT10", False),
                 {"percent": 10, "discount": 1000, "total_after_discount": 9000})


def welcome_conditions():
    assert_equal(student.calculate_offer(19999, "WELCOME15", True),
                 {"percent": 0, "discount": 0, "total_after_discount": 19999})
    assert_equal(student.calculate_offer(20000, "WELCOME15", True),
                 {"percent": 15, "discount": 3000, "total_after_discount": 17000})
    assert_equal(student.calculate_offer(20000, "WELCOME15", False),
                 {"percent": 5, "discount": 1000, "total_after_discount": 19000})


def higher_rate_only():
    assert_equal(student.calculate_offer(100000, "STUDENT10", False),
                 {"percent": 15, "discount": 15000, "total_after_discount": 85000})
    assert_equal(student.calculate_offer(50000, "STUDENT10", False),
                 {"percent": 10, "discount": 5000, "total_after_discount": 45000})
    assert_equal(student.calculate_offer(50000, "WELCOME15", True),
                 {"percent": 15, "discount": 7500, "total_after_discount": 42500})
    assert_equal(student.calculate_offer(50000, "WELCOME15", False),
                 {"percent": 10, "discount": 5000, "total_after_discount": 45000})


def normalize_and_unknown():
    assert_equal(student.calculate_offer(20000, "  student10  ", False),
                 {"percent": 10, "discount": 2000, "total_after_discount": 18000})
    assert_equal(student.calculate_offer(20000, " WelCome15 ", True),
                 {"percent": 15, "discount": 3000, "total_after_discount": 17000})
    assert_equal(student.calculate_offer(20000, "UNKNOWN", True),
                 {"percent": 5, "discount": 1000, "total_after_discount": 19000})


def money_rounding():
    assert_equal(student.calculate_offer(20001, "", False),
                 {"percent": 5, "discount": 1000.05, "total_after_discount": 19000.95})
    assert_equal(student.calculate_offer(111111, "", False),
                 {"percent": 15, "discount": 16666.65, "total_after_discount": 94444.35})


def independent_calls():
    first = student.calculate_offer(20000, "WELCOME15", True)
    first["percent"] = 99
    assert_equal(student.calculate_offer(20000, "WELCOME15", False),
                 {"percent": 5, "discount": 1000, "total_after_discount": 19000})
    assert_equal(student.calculate_offer(0, "STUDENT10", True),
                 {"percent": 0, "discount": 0, "total_after_discount": 0})


CASES = [
    ("Нулевая сумма", zero_subtotal),
    ("Все границы автоматической скидки", automatic_boundaries),
    ("STUDENT10: ниже и ровно на минимуме", student_threshold),
    ("WELCOME15: сумма и первая покупка", welcome_conditions),
    ("Выбор большего процента", higher_rate_only),
    ("Регистр, пробелы и неизвестный код", normalize_and_unknown),
    ("Денежное округление", money_rounding),
    ("Результаты разных вызовов независимы", independent_calls),
]

if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
