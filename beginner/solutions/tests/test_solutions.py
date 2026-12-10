"""Проверки всех 22 обязательных случаев из шести заданий.

Запуск из папки solutions:
    python -m unittest discover -s tests -v

Шесть тестовых методов содержат 3 + 3 + 3 + 3 + 5 + 5 случаев.
Каждый скрипт запускается заново с заранее подготовленным вводом.
Все используемые модули входят в стандартную библиотеку Python.
"""

import ast
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


SOLUTIONS = Path(__file__).resolve().parents[1]


def run_solution(filename, answers=()):
    """Запустить настоящий файл и получить его переменные и напечатанный текст."""
    output = StringIO()
    with patch("builtins.input", side_effect=list(answers)):
        with redirect_stdout(output):
            variables = runpy.run_path(str(SOLUTIONS / filename), run_name="__main__")
    return variables, output.getvalue()


def run_total_with_prices(test_prices):
    """Заменить только исходные данные prices; выполнить исходный алгоритм.

    README просит временно менять список вручную. Тест делает то же самое
    в памяти: файл решения на диске остаётся прежним.
    """
    path = SOLUTIONS / "03_total.py"
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    replacements = 0

    for statement in tree.body:
        if isinstance(statement, ast.Assign):
            is_prices = any(
                isinstance(target, ast.Name) and target.id == "prices"
                for target in statement.targets
            )
            if is_prices:
                if not isinstance(statement.value, ast.List):
                    raise AssertionError("Начальные данные prices должны быть списком.")
                statement.value = ast.List(
                    elts=[ast.Constant(value=value) for value in test_prices],
                    ctx=ast.Load(),
                )
                replacements += 1

    if replacements != 1:
        raise AssertionError("Ожидалось одно начальное присваивание prices.")

    ast.fix_missing_locations(tree)
    variables = {"__name__": "__main__", "__file__": str(path)}
    output = StringIO()
    with redirect_stdout(output):
        exec(compile(tree, str(path), "exec"), variables)
    return variables, output.getvalue()


class BeginnerSolutionTests(unittest.TestCase):
    def assert_printed_number(self, output, label, expected):
        """Числа 28500 и 28500.0 считаются одинаковыми, как требует README."""
        lines = [line for line in output.splitlines() if line.startswith(label)]
        self.assertEqual(len(lines), 1, f"Ожидалась одна строка {label!r}: {output!r}")
        number_text = lines[0][len(label):].strip().split()[0]
        self.assertEqual(float(number_text), expected)

    def test_01_receipt_three_cases(self):
        cases = [
            ("Alex", "1", 8000),
            ("Dana", "3", 24000),
            ("Sam", "5", 40000),
        ]
        for customer, quantity_text, expected_total in cases:
            with self.subTest(customer=customer, quantity=quantity_text):
                values, output = run_solution("01_receipt.py", [customer, quantity_text])
                self.assertEqual(values["name"], customer)
                self.assertIs(type(values["quantity"]), int)
                self.assertEqual(values["quantity"], int(quantity_text))
                self.assertEqual(values["total"], expected_total)
                self.assertIn(f"Customer: {customer}\n", output)
                self.assertIn("Product: Mouse\n", output)
                self.assert_printed_number(output, "Quantity:", int(quantity_text))
                self.assert_printed_number(output, "Total:", expected_total)

    def test_02_discount_three_cases(self):
        cases = [
            (19999, 0, 0, 19999),
            (20000, 5, 1000, 19000),
            (30000, 5, 1500, 28500),
        ]
        for subtotal, rate, amount, final_total in cases:
            with self.subTest(subtotal=subtotal):
                values, output = run_solution("02_discount.py", [str(subtotal)])
                self.assertEqual(values["discount_percent"], rate)
                self.assertEqual(values["discount_amount"], amount)
                self.assertEqual(values["final_total"], final_total)
                self.assert_printed_number(output, "Discount:", rate)
                self.assert_printed_number(output, "Discount amount:", amount)
                self.assert_printed_number(output, "To pay:", final_total)

    def test_03_total_three_cases(self):
        cases = [
            ([8000, 12000, 2500], 22500),
            ([500, 1500], 2000),
            ([], 0),
        ]
        for prices, expected_total in cases:
            with self.subTest(prices=prices):
                values, output = run_total_with_prices(prices)
                self.assertEqual(values["total"], expected_total)
                self.assertEqual(values["prices"], prices)
                self.assert_printed_number(output, "Total:", expected_total)

    def test_04_delivery_three_cases(self):
        values, output = run_solution("04_delivery.py")
        calculate_delivery = values["calculate_delivery"]
        cases = [(0, 0), (29999, 1500), (30000, 0)]

        for subtotal, expected_delivery in cases:
            with self.subTest(subtotal=subtotal):
                direct_output = StringIO()
                with redirect_stdout(direct_output):
                    actual = calculate_delivery(subtotal)
                self.assertEqual(actual, expected_delivery)
                self.assertIs(type(actual), int)
                self.assertEqual(direct_output.getvalue(), "")
                self.assert_printed_number(
                    output, f"Subtotal {subtotal} -> delivery:", expected_delivery
                )

    def test_05_search_five_cases_and_unchanged_catalog(self):
        catalog = ["Laptop", "Headphones", "Keyboard", "Mouse"]
        cases = [
            ("head", ["Headphones"]),
            ("  MOU  ", ["Mouse"]),
            ("camera", []),
            ("   ", []),
            ("o", ["Laptop", "Headphones", "Keyboard", "Mouse"]),
        ]
        for keyword, expected in cases:
            with self.subTest(keyword=keyword):
                values, output = run_solution("05_search.py", [keyword])
                self.assertEqual(values["matches"], expected)
                self.assertEqual(values["names"], catalog)
                self.assertIn(f"Found: {expected}\n", output)

                # Проверяем и функцию отдельно: она возвращает новый список,
                # сохраняя исходные названия и исходный каталог.
                names = catalog.copy()
                actual = values["search_names"](names, keyword)
                self.assertEqual(actual, expected)
                self.assertIsNot(actual, names)
                self.assertEqual(names, catalog)

    def test_06_cart_five_cases(self):
        cases = [
            (["mouse", "notebook", "done"], ["mouse", "notebook"], 10500, False),
            (["mouse", "mouse", "done"], ["mouse", "mouse"], 16000, False),
            (["mouse", "tablet", "notebook", "done"], ["mouse", "notebook"], 10500, True),
            (["done"], [], 0, False),
            (["  KEYBOARD  ", "done"], ["keyboard"], 12000, False),
        ]
        for answers, expected_cart, expected_total, has_unknown in cases:
            with self.subTest(answers=answers):
                values, output = run_solution("06_cart.py", answers)
                self.assertEqual(values["cart"], expected_cart)
                self.assertEqual(values["total"], expected_total)
                self.assertIn(f"Cart: {expected_cart}\n", output)
                self.assert_printed_number(output, "Items:", len(expected_cart))
                self.assert_printed_number(output, "Total:", expected_total)
                self.assertEqual("Unknown product" in output, has_unknown)


if __name__ == "__main__":
    unittest.main(verbosity=2)
