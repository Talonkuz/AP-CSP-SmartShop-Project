"""Behavioral tests for the SmartShop teaching solution.

Run from the SmartShop directory:
    python -m unittest discover -s tests -v

Cases 1–22 in TESTING.md are covered below. Tests use fresh copies of the
catalog and simulated keyboard input; no real payment is performed.
"""

from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import smartshop


class SmartShopTests(unittest.TestCase):
    def setUp(self):
        self.products = deepcopy(smartshop.products)
        self.cart = []
        self.history = []

    def quiet_call(self, function, *args):
        with redirect_stdout(StringIO()):
            return function(*args)

    def snapshot(self):
        return deepcopy((self.products, self.cart, self.history))

    def checkout(self, answers):
        output = StringIO()
        with patch("builtins.input", side_effect=answers), redirect_stdout(output):
            order = smartshop.checkout(self.products, self.cart, self.history)
        return order, output.getvalue()

    def standard_cart(self):
        self.cart[:] = [
            {"product_id": 2, "quantity": 2},
            {"product_id": 3, "quantity": 1},
            {"product_id": 4, "quantity": 1},
        ]

    def test_01_catalog_has_required_data_and_can_be_displayed(self):
        # Repository test 1: at least ten products, visible names and amounts.
        self.assertGreaterEqual(len(self.products), 10)
        self.assertGreaterEqual(len({p["category"] for p in self.products}), 3)
        self.assertEqual(len({p["id"] for p in self.products}), len(self.products))
        output = StringIO()
        with redirect_stdout(output):
            smartshop.show_products(self.products)
        text = output.getvalue().replace(",", "").replace(" ", "")
        for product in self.products:
            with self.subTest(product=product["id"]):
                self.assertIs(type(product["id"]), int)
                self.assertGreater(product["id"], 0)
                self.assertIs(type(product["price"]), int)
                self.assertGreater(product["price"], 0)
                self.assertIs(type(product["stock"]), int)
                self.assertGreaterEqual(product["stock"], 0)
                self.assertTrue(product["name"].strip())
                self.assertTrue(product["category"].strip())
                self.assertIn(product["name"].replace(" ", ""), text)
                self.assertIn(str(product["price"]), text)
                self.assertIn(str(product["stock"]), text)

    def test_02_search_ignores_case_spaces_and_accepts_partial_names(self):
        # Repository tests 2 and 3.
        for keyword in ("head", " HEAD ", "Headphones"):
            with self.subTest(keyword=keyword):
                result = smartshop.search_products(self.products, keyword)
                self.assertEqual([p["id"] for p in result], [2])
        education = smartshop.search_products(self.products, "  EDU  ")
        self.assertEqual({p["id"] for p in education}, {5, 6, 7, 8, 10})

    def test_03_missing_and_empty_searches_return_no_matches(self):
        # Repository tests 4 and 21; blank input must not match everything.
        for keyword in ("zzzz-no-such-product", "", "   "):
            with self.subTest(keyword=keyword):
                self.assertEqual(smartshop.search_products(self.products, keyword), [])

    def test_04_find_product_reaches_last_item_and_handles_unknown_id(self):
        # Regression: the original starter returned None inside the first loop.
        for expected in self.products:
            with self.subTest(product_id=expected["id"]):
                actual = smartshop.find_product(self.products, expected["id"])
                self.assertIs(actual, expected)
        self.assertIsNone(smartshop.find_product(self.products, 999))
        self.assertIsNone(smartshop.find_product([], 1))

    def test_05_add_new_and_repeated_product_keeps_one_cart_line(self):
        # Repository tests 5 and 6.
        stocks_before = deepcopy(self.products)
        self.assertTrue(self.quiet_call(smartshop.add_to_cart, self.products, self.cart, 4, 1))
        self.assertEqual(self.cart, [{"product_id": 4, "quantity": 1}])
        self.assertTrue(self.quiet_call(smartshop.add_to_cart, self.products, self.cart, 4, 2))
        self.assertEqual(self.cart, [{"product_id": 4, "quantity": 3}])
        self.assertEqual(self.products, stocks_before)

    def test_06_stock_limit_includes_quantity_already_in_cart(self):
        # Repository test 7: 8 + 5 exceeds Headphones' stock of 12.
        self.cart[:] = [{"product_id": 2, "quantity": 8}]
        before = self.snapshot()
        self.assertFalse(self.quiet_call(smartshop.add_to_cart, self.products, self.cart, 2, 5))
        self.assertEqual(self.snapshot(), before)
        self.assertTrue(self.quiet_call(smartshop.add_to_cart, self.products, self.cart, 2, 4))
        self.assertEqual(self.cart[0]["quantity"], 12)
        self.assertEqual(smartshop.find_product(self.products, 2)["stock"], 12)

    def test_07_add_rejects_invalid_quantities_without_mutating(self):
        # Repository test 8, plus numeric strings, floats and bools.
        for quantity in (-2, 0, 1.5, True, "2"):
            with self.subTest(quantity=quantity):
                before = self.snapshot()
                self.assertFalse(self.quiet_call(smartshop.add_to_cart, self.products, self.cart, 4, quantity))
                self.assertEqual(self.snapshot(), before)

    def test_08_unknown_and_out_of_stock_products_cannot_be_added(self):
        for product_id in (999, 9):
            with self.subTest(product_id=product_id):
                before = self.snapshot()
                self.assertFalse(self.quiet_call(smartshop.add_to_cart, self.products, self.cart, product_id, 1))
                self.assertEqual(self.snapshot(), before)

    def test_09_remove_part_of_quantity_leaves_the_cart_line(self):
        # Repository test 9.
        self.cart[:] = [{"product_id": 4, "quantity": 3}]
        stocks_before = deepcopy(self.products)
        self.assertTrue(self.quiet_call(smartshop.remove_from_cart, self.cart, 4, 1))
        self.assertEqual(self.cart, [{"product_id": 4, "quantity": 2}])
        self.assertEqual(self.products, stocks_before)

    def test_10_remove_entire_quantity_removes_the_cart_line(self):
        # Repository test 10.
        self.cart[:] = [{"product_id": 4, "quantity": 2}]
        self.assertTrue(self.quiet_call(smartshop.remove_from_cart, self.cart, 4, 2))
        self.assertEqual(self.cart, [])

    def test_11_invalid_removal_preserves_cart(self):
        self.cart[:] = [{"product_id": 4, "quantity": 2}]
        for product_id, quantity in ((999, 1), (4, 3), (4, 0), (4, -1), (4, 1.5), (4, True), (4, "1")):
            with self.subTest(product_id=product_id, quantity=quantity):
                before = self.snapshot()
                self.assertFalse(self.quiet_call(smartshop.remove_from_cart, self.cart, product_id, quantity))
                self.assertEqual(self.snapshot(), before)

    def test_12_cart_total_and_display_follow_price_times_quantity(self):
        # Repository test 11: 2*15000 + 12000 + 8000 = 50000.
        self.standard_cart()
        before = self.snapshot()
        self.assertEqual(smartshop.calculate_total(self.products, self.cart), 50000)
        self.assertIs(type(smartshop.calculate_total(self.products, self.cart)), int)
        output = StringIO()
        with redirect_stdout(output):
            smartshop.show_cart(self.products, self.cart)
        for name in ("Headphones", "Keyboard", "Mouse"):
            self.assertIn(name, output.getvalue())
        self.assertEqual(self.snapshot(), before)

    def test_13_discount_boundaries(self):
        # Repository test 12, including the value immediately below each step.
        cases = ((0, 0), (19999, 0), (20000, 5), (49999, 5), (50000, 10), (99999, 10), (100000, 15))
        for subtotal, rate in cases:
            with self.subTest(subtotal=subtotal):
                actual = smartshop.calculate_discount(subtotal)
                self.assertEqual(actual, rate)
                self.assertIs(type(actual), int)

    def test_14_delivery_boundaries(self):
        # Repository test 14, plus the empty-cart boundary.
        for subtotal, charge in ((0, 0), (1, 1500), (29999, 1500), (30000, 0), (100000, 0)):
            with self.subTest(subtotal=subtotal):
                self.assertEqual(smartshop.calculate_delivery(subtotal), charge)

    def test_15_recommendations_respect_budget_category_stock_and_sorting(self):
        # Repository test 15; price == budget is allowed.
        before = deepcopy(self.products)
        for budget, expected_ids in ((10000, [4]), (8000, [4]), (12000, [4, 3]), (20000, [4, 3])):
            with self.subTest(budget=budget):
                results = smartshop.recommend_products(self.products, budget, "  aCCessOries  ")
                self.assertEqual([p["id"] for p in results], expected_ids)
                self.assertIsNot(results, self.products)
        self.assertEqual(self.products, before)

    def test_16_recommendations_can_return_an_empty_list(self):
        for budget, category in ((0, "Accessories"), (7999, "Accessories"), (999999, "Unknown")):
            with self.subTest(budget=budget, category=category):
                self.assertEqual(smartshop.recommend_products(self.products, budget, category), [])

    def test_17_empty_cart_checkout_does_not_prompt_or_mutate(self):
        # Repository test 20.
        before = self.snapshot()
        with patch("builtins.input") as keyboard, redirect_stdout(StringIO()):
            self.assertIsNone(smartshop.checkout(self.products, self.cart, self.history))
        keyboard.assert_not_called()
        self.assertEqual(self.snapshot(), before)

    def test_18_corrupt_cart_is_rejected_before_input_without_changes(self):
        malformed_carts = [
            [{"product_id": 999, "quantity": 1}],
            [{"product_id": 4}],
            [{"quantity": 1}],
            [{"product_id": 4, "quantity": 0}],
            [{"product_id": 4, "quantity": -1}],
            [{"product_id": 4, "quantity": 1.5}],
            [{"product_id": 4, "quantity": True}],
            [{"product_id": 4, "quantity": 1}, {"product_id": 4, "quantity": 1}],
            ["not a cart dictionary"],
        ]
        for malformed in malformed_carts:
            with self.subTest(cart=malformed):
                self.cart[:] = deepcopy(malformed)
                before = self.snapshot()
                with patch("builtins.input") as keyboard, redirect_stdout(StringIO()):
                    self.assertIsNone(smartshop.checkout(self.products, self.cart, self.history))
                keyboard.assert_not_called()
                self.assertEqual(self.snapshot(), before)

    def test_19_insufficient_budget_does_not_change_any_business_data(self):
        # Repository test 16; even one KZT short must prevent a purchase.
        self.standard_cart()
        before = self.snapshot()
        order, output = self.checkout(["Alex", "44999", ""])
        self.assertIsNone(order)
        self.assertTrue(output.strip())
        self.assertEqual(self.snapshot(), before)

    def test_20_cancelled_checkout_keeps_stock_cart_and_history(self):
        # Repository test 17.
        self.standard_cart()
        before = self.snapshot()
        order, _ = self.checkout(["Alex", "60000", "", "no"])
        self.assertIsNone(order)
        self.assertEqual(self.snapshot(), before)

    def test_21_successful_checkout_commits_once_and_returns_full_order(self):
        # Repository test 18, using the worked example from REQUIREMENTS.md.
        self.standard_cart()
        before = deepcopy(self.products)
        order, output = self.checkout(["Alex", "60000", "", "yes"])
        self.assertIsInstance(order, dict)
        expected = {
            "order_id": 1001, "customer": "Alex", "subtotal": 50000,
            "discount_percent": 10, "discount": 5000, "delivery": 0,
            "total": 45000, "budget": 60000, "remaining": 15000,
            "status": "Completed",
        }
        for key, value in expected.items():
            with self.subTest(field=key):
                self.assertEqual(order[key], value)
        self.assertTrue(order["date"])
        self.assertEqual(self.history, [order])
        self.assertEqual(self.cart, [])
        expected_items = [
            {"product_id": 2, "name": "Headphones", "price": 15000, "quantity": 2, "line_total": 30000},
            {"product_id": 3, "name": "Keyboard", "price": 12000, "quantity": 1, "line_total": 12000},
            {"product_id": 4, "name": "Mouse", "price": 8000, "quantity": 1, "line_total": 8000},
        ]
        self.assertEqual(order["items"], expected_items)
        for product, original in zip(self.products, before):
            sold = {2: 2, 3: 1, 4: 1}.get(product["id"], 0)
            self.assertEqual(product["stock"], original["stock"] - sold)
        for item in expected_items:
            self.assertIn(item["name"], output)
        self.assertIn("Alex", output)
        self.assertIn("1001", output)

    def test_22_promo_uses_higher_discount_and_never_adds_rates(self):
        # Repository test 13: five Backpacks cost 100000 -> 15%, not 25%.
        for quantity, promo, expected_rate in ((5, "STUDENT10", 15), (1, " student10 ", 10), (1, "UNKNOWN", 5)):
            with self.subTest(quantity=quantity, promo=promo):
                self.setUp()
                self.cart[:] = [{"product_id": 5, "quantity": quantity}]
                order, _ = self.checkout(["Alex", "200000", promo, "yes"])
                self.assertEqual(order["discount_percent"], expected_rate)
                self.assertEqual(order["discount"], 20000 * quantity * expected_rate / 100)

    def test_23_delivery_uses_subtotal_before_discount(self):
        self.cart[:] = [{"product_id": 2, "quantity": 2}]
        order, _ = self.checkout(["Alex", "27000", "STUDENT10", "yes"])
        self.assertEqual(order["subtotal"], 30000)
        self.assertEqual(order["discount"], 3000)
        self.assertEqual(order["delivery"], 0)
        self.assertEqual(order["total"], 27000)
        self.assertEqual(order["remaining"], 0)

    def test_24_budget_exactly_equal_to_total_is_enough(self):
        self.standard_cart()
        order, _ = self.checkout(["Alex", "45000", "", "yes"])
        self.assertIsNotNone(order)
        self.assertEqual(order["remaining"], 0)

    def test_25_history_is_a_snapshot_not_a_live_catalog_or_cart_reference(self):
        self.cart[:] = [{"product_id": 4, "quantity": 2}]
        original_cart_item = self.cart[0]
        order, _ = self.checkout(["Alex", "50000", "", "yes"])
        original_order = deepcopy(order)
        product = smartshop.find_product(self.products, 4)
        product["name"] = "Renamed Mouse"
        product["price"] = 1
        original_cart_item["quantity"] = 999
        self.cart.append({"product_id": 4, "quantity": 1})
        self.assertEqual(self.history[0], original_order)

    def test_26_two_orders_have_unique_ids_and_accumulate_history(self):
        # Repository test 22: purchase the same product twice.
        initial_stock = smartshop.find_product(self.products, 4)["stock"]
        orders = []
        for customer in ("Alex", "Dana"):
            self.assertTrue(self.quiet_call(smartshop.add_to_cart, self.products, self.cart, 4, 1))
            order, _ = self.checkout([customer, "10000", "", "yes"])
            orders.append(order)
        self.assertEqual([order["order_id"] for order in orders], [1001, 1002])
        self.assertEqual(len(self.history), 2)
        self.assertEqual(sum(order["total"] for order in self.history), 19000)
        self.assertEqual(smartshop.find_product(self.products, 4)["stock"], initial_stock - 2)

    def test_27_history_display_handles_empty_and_completed_orders(self):
        self.quiet_call(smartshop.show_history, self.history)
        self.standard_cart()
        order, _ = self.checkout(["Alex", "60000", "", "yes"])
        before = self.snapshot()
        output = StringIO()
        with redirect_stdout(output):
            smartshop.show_history(self.history)
        normalized = output.getvalue().replace(",", "").replace(" ", "")
        self.assertIn(str(order["order_id"]), normalized)
        self.assertIn("45000", normalized)
        self.assertIn("5000", normalized)
        self.assertEqual(self.snapshot(), before)

    def test_28_quantity_reader_recovers_from_letters_zero_and_negatives(self):
        # Repository test 19: invalid input must re-prompt, not crash.
        answers = ["abc", "0", "-2", "1.5", "3"]
        with patch("builtins.input", side_effect=answers), redirect_stdout(StringIO()):
            self.assertEqual(smartshop.read_positive_int("Quantity: "), 3)

    def test_29_budget_reader_rejects_nonfinite_and_negative_values(self):
        answers = ["abc", "-1", "nan", "inf", "-inf", "12.345"]
        with patch("builtins.input", side_effect=answers), redirect_stdout(StringIO()):
            self.assertEqual(smartshop.read_budget("Budget: "), round(12.345, 2))
        with patch("builtins.input", return_value="0"), redirect_stdout(StringIO()):
            self.assertEqual(smartshop.read_budget("Budget: "), 0)

    def test_30_name_reader_rejects_empty_and_strips_spaces(self):
        with patch("builtins.input", side_effect=["", "   ", "  Alex  "]), redirect_stdout(StringIO()):
            self.assertEqual(smartshop.read_nonempty("Name: "), "Alex")

    def test_31_confirmation_reprompts_and_accepts_yes_no_ignoring_case(self):
        for answer, expected in ((" YeS ", True), (" NO ", False)):
            with self.subTest(answer=answer):
                with patch("builtins.input", side_effect=["maybe", answer]), redirect_stdout(StringIO()):
                    self.assertIs(smartshop.read_confirmation(), expected)

    def test_32_invalid_menu_choice_returns_to_menu_and_zero_exits(self):
        output = StringIO()
        with patch.object(smartshop, "products", self.products), patch.object(smartshop, "cart", self.cart), patch.object(smartshop, "history", self.history):
            with patch("builtins.input", side_effect=["not-a-choice", "0"]), redirect_stdout(output):
                smartshop.main()
        self.assertTrue(output.getvalue().strip())
        self.assertEqual(self.cart, [])
        self.assertEqual(self.history, [])

    def test_33_empty_cart_total_is_zero_and_display_is_safe(self):
        self.assertEqual(smartshop.calculate_total(self.products, self.cart), 0)
        self.quiet_call(smartshop.show_cart, self.products, self.cart)

    def test_34_checkout_rechecks_current_stock_before_prompting(self):
        self.cart[:] = [{"product_id": 4, "quantity": 3}]
        smartshop.find_product(self.products, 4)["stock"] = 2
        before = self.snapshot()
        with patch("builtins.input") as keyboard, redirect_stdout(StringIO()):
            self.assertIsNone(smartshop.checkout(self.products, self.cart, self.history))
        keyboard.assert_not_called()
        self.assertEqual(self.snapshot(), before)

    def test_35_user_catalog_is_preserved_and_new_products_are_searchable(self):
        # Preserve the student's first eight products, including their choices
        # of names, prices, stock and categories for Controller and Mixer.
        expected = [
            (1, "Laptop", 250000, 5, "Electronics"),
            (2, "Headphones", 15000, 12, "Electronics"),
            (3, "Keyboard", 12000, 8, "Accessories"),
            (4, "Mouse", 8000, 15, "Accessories"),
            (5, "Backpack", 20000, 7, "Education"),
            (6, "Notebook", 2500, 30, "Education"),
            (7, "Controller", 3500, 25, "Education"),
            (8, "Mixer", 4500, 23, "Education"),
        ]
        for product_id, name, price, stock, category in expected:
            with self.subTest(product_id=product_id):
                self.assertEqual(
                    smartshop.find_product(self.products, product_id),
                    {"id": product_id, "name": name, "price": price,
                     "stock": stock, "category": category},
                )
        for keyword, product_id in (("  CONT  ", 7), ("mIX", 8)):
            with self.subTest(keyword=keyword):
                matches = smartshop.search_products(self.products, keyword)
                self.assertEqual([product["id"] for product in matches], [product_id])
        for budget, expected_ids in ((3500, [10, 6, 7]), (4500, [10, 6, 7, 8])):
            with self.subTest(education_budget=budget):
                matches = smartshop.recommend_products(self.products, budget, "Education")
                self.assertEqual([product["id"] for product in matches], expected_ids)

    def test_36_controller_and_mixer_complete_checkout(self):
        # Real use of the student's new items through the public cart API.
        self.assertTrue(self.quiet_call(smartshop.add_to_cart, self.products, self.cart, 7, 2))
        self.assertTrue(self.quiet_call(smartshop.add_to_cart, self.products, self.cart, 8, 1))
        self.assertEqual(smartshop.calculate_total(self.products, self.cart), 11500)
        order, output = self.checkout(["Dana", "15000", " student10 ", "yes"])

        expected_amounts = {
            "subtotal": 11500, "discount_percent": 10, "discount": 1150,
            "delivery": 1500, "total": 11850, "budget": 15000,
            "remaining": 3150,
        }
        for field, value in expected_amounts.items():
            with self.subTest(field=field):
                self.assertEqual(order[field], value)
        self.assertEqual(order["items"], [
            {"product_id": 7, "name": "Controller", "price": 3500,
             "quantity": 2, "line_total": 7000},
            {"product_id": 8, "name": "Mixer", "price": 4500,
             "quantity": 1, "line_total": 4500},
        ])
        self.assertEqual(smartshop.find_product(self.products, 7)["stock"], 23)
        self.assertEqual(smartshop.find_product(self.products, 8)["stock"], 22)
        self.assertEqual(self.cart, [])
        self.assertEqual(self.history, [order])
        self.assertIn("Controller", output)
        self.assertIn("Mixer", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
