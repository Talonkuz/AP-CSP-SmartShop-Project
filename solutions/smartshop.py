"""SmartShop: полное решение пользовательского проекта для разбора на уроке.

Основа: https://github.com/Talonkuz/AP-CSP-SmartShop-Project
Реализация и русские комментарии подготовлены с помощью ИИ для преподавателя.
Запуск: python smartshop.py. Зависимости: только стандартная библиотека Python 3.
Данные живут в памяти до выхода; оплата является учебной имитацией.
"""

from datetime import datetime
from math import isfinite


# Список = весь каталог. Каждый словарь внутри списка = карточка одного товара.
products = [
    {"id": 1, "name": "Laptop", "price": 250000, "stock": 5, "category": "Electronics"},
    {"id": 2, "name": "Headphones", "price": 15000, "stock": 12, "category": "Electronics"},
    {"id": 3, "name": "Keyboard", "price": 12000, "stock": 8, "category": "Accessories"},
    {"id": 4, "name": "Mouse", "price": 8000, "stock": 15, "category": "Accessories"},
    {"id": 5, "name": "Backpack", "price": 20000, "stock": 7, "category": "Education"},
    {"id": 6, "name": "Notebook", "price": 2500, "stock": 30, "category": "Education"},
    {"id": 7, "name": "Controller", "price": 3500, "stock": 25, "category": "Education"},
    {"id": 8, "name": "Mixer", "price": 4500, "stock": 23, "category": "Education"},
    {"id": 9, "name": "Desk Lamp", "price": 14000, "stock": 0, "category": "Accessories"},
    {"id": 10, "name": "Pen Set", "price": 1500, "stock": 20, "category": "Education"},
]
cart = []
history = []


def money(amount):
    """Одинаковое оформление денежных сумм во всех сообщениях."""
    return f"{amount:,.2f}".replace(",", " ") + " KZT"


def read_positive_int(prompt):
    """Спрашиваем снова, пока не получим целое число больше нуля."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Enter a whole number, for example 2.")
            continue
        if value <= 0:
            print("The number must be greater than zero.")
            continue
        return value


def read_budget(prompt):
    """Бюджет неотрицателен. Дробную часть можно отделять точкой или запятой."""
    while True:
        try:
            value = float(input(prompt).strip().replace(",", "."))
        except ValueError:
            print("Enter a number, for example 60000 or 60000.50.")
            continue
        # float принимает nan и inf; это не допустимые денежные суммы.
        if not isfinite(value) or value < 0:
            print("Enter a finite budget of zero or more.")
            continue
        return round(value, 2)


def read_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_confirmation():
    while True:
        answer = input("Confirm purchase (yes/no): ").strip().lower()
        if answer in ("yes", "y", "да"):
            return True
        if answer in ("no", "n", "нет"):
            return False
        print("Please enter yes or no.")


def show_products(products):
    """Печатаем настоящий ID: он не зависит от места товара в списке."""
    if not products:
        print("No products found.")
        return
    for product in products:
        stock_text = str(product["stock"])
        if product["stock"] == 0:
            stock_text += " (OUT OF STOCK)"
        print(
            f"ID {product['id']}: {product['name']} | "
            f"{money(product['price'])} | Stock: {stock_text} | "
            f"{product['category']}"
        )


def find_product(products, product_id):
    """Возвращаем карточку товара или None, если такого ID нет."""
    # bool является подклассом int, поэтому здесь проверяется именно тип int.
    if type(product_id) is not int or product_id <= 0:
        return None
    for product in products:
        if product["id"] == product_id:
            return product
    # Это ПОСЛЕ цикла: прежде чем отказать, нужно проверить все товары.
    return None


def search_products(products, keyword):
    keyword = keyword.strip().lower()
    results = []
    if not keyword:
        return results
    for product in products:
        if (keyword in product["name"].lower()
                or keyword in product["category"].lower()):
            results.append(product)
    return results


def add_to_cart(products, cart, product_id, quantity):
    """Возвращаем True при успехе, False при отказе; склад не меняем."""
    product = find_product(products, product_id)
    if product is None:
        print("Unknown product ID.")
        return False
    if type(quantity) is not int or quantity <= 0:
        print("Quantity must be a positive whole number.")
        return False

    existing_item = None
    already_in_cart = 0
    for item in cart:
        if item["product_id"] == product_id:
            existing_item = item
            already_in_cart = item["quantity"]
            break

    if already_in_cart + quantity > product["stock"]:
        print(f"Not enough stock. In stock: {product['stock']}; "
              f"already in cart: {already_in_cart}.")
        return False

    if existing_item is None:
        cart.append({"product_id": product_id, "quantity": quantity})
    else:
        existing_item["quantity"] += quantity
    print(f"Added: {product['name']} x {quantity}.")
    return True


def remove_from_cart(cart, product_id, quantity):
    if type(product_id) is not int or product_id <= 0:
        print("Product ID must be a positive whole number.")
        return False
    if type(quantity) is not int or quantity <= 0:
        print("Quantity must be a positive whole number.")
        return False
    for item in cart:
        if item["product_id"] == product_id:
            if quantity > item["quantity"]:
                print("Cannot remove more than the cart contains.")
                return False
            item["quantity"] -= quantity
            if item["quantity"] == 0:
                cart.remove(item)
            print(f"Removed quantity: {quantity}.")
            # Выходим сразу: не продолжаем обход изменённого списка.
            return True
    print("This product is not in the cart.")
    return False


def validate_cart(products, cart):
    """None означает, что ошибок нет; иначе возвращаем описание ошибки."""
    seen_ids = []
    for item in cart:
        if not isinstance(item, dict):
            return "The cart contains an invalid entry."
        product_id = item.get("product_id")
        quantity = item.get("quantity")
        product = find_product(products, product_id)
        if product is None:
            return "The cart contains an unknown product ID."
        if product_id in seen_ids:
            return "The cart contains duplicate product IDs."
        seen_ids.append(product_id)
        if type(quantity) is not int or quantity <= 0:
            return "The cart contains an invalid quantity."
        if quantity > product["stock"]:
            return f"Not enough stock for {product['name']}."
    return None


def calculate_total(products, cart):
    total = 0
    for item in cart:
        product = find_product(products, item["product_id"])
        if product is None:
            raise ValueError("The cart contains an unknown product ID.")
        total += product["price"] * item["quantity"]
    return total


def show_cart(products, cart):
    if not cart:
        print("Your cart is empty.")
        return
    error = validate_cart(products, cart)
    if error:
        print(error)
        return
    print("\nSHOPPING CART")
    for item in cart:
        product = find_product(products, item["product_id"])
        line_total = product["price"] * item["quantity"]
        print(f"ID {product['id']}: {product['name']} x {item['quantity']} "
              f"= {money(line_total)}")
    print(f"Subtotal before discounts: {money(calculate_total(products, cart))}")


def calculate_discount(total):
    # Самую большую границу проверяем первой: 100000 также больше 20000.
    if total >= 100000:
        return 15
    elif total >= 50000:
        return 10
    elif total >= 20000:
        return 5
    else:
        return 0


def calculate_delivery(total):
    # total здесь всегда означает сумму ДО скидки.
    if total == 0 or total >= 30000:
        return 0
    return 1500


def recommend_products(products, budget, category):
    """Фильтруем цену одной штуки, остаток и категорию; сортируем по цене."""
    recommendations = []
    category = category.strip().lower()
    for product in products:
        if (product["price"] <= budget
                and product["stock"] > 0
                and product["category"].lower() == category):
            recommendations.append(product)
    recommendations.sort(key=lambda product: product["price"])
    return recommendations


def print_receipt(order):
    print(f"\nSMARTSHOP - ORDER #{order['order_id']}")
    print(f"Date: {order['date']}")
    print(f"Customer: {order['customer']}")
    for item in order["items"]:
        print(f"{item['name']}: {money(item['price'])} x {item['quantity']} "
              f"= {money(item['line_total'])}")
    print(f"Subtotal: {money(order['subtotal'])}")
    print(f"Discount {order['discount_percent']}%: -{money(order['discount'])}")
    print(f"Delivery: {money(order['delivery'])}")
    print(f"TOTAL: {money(order['total'])}")
    print(f"Budget: {money(order['budget'])}")
    print(f"Remaining: {money(order['remaining'])}")
    print("PAYMENT SUCCESSFUL (simulation)")


def checkout(products, cart, history):
    if not cart:
        print("Your cart is empty. Nothing to purchase.")
        return None
    error = validate_cart(products, cart)
    if error:
        print(error)
        return None

    customer = read_nonempty("Customer name: ")
    budget = read_budget("Your budget in KZT: ")
    promo = input("Promo code (Enter to skip): ").strip().upper()
    subtotal = calculate_total(products, cart)
    auto_discount = calculate_discount(subtotal)
    promo_discount = 0
    if promo == "STUDENT10":
        promo_discount = 10
    elif promo:
        print("Unknown promo code; automatic discount still applies.")
    discount_percent = max(auto_discount, promo_discount)
    discount_amount = round(subtotal * discount_percent / 100, 2)
    delivery = calculate_delivery(subtotal)
    final_total = round(subtotal - discount_amount + delivery, 2)

    show_cart(products, cart)
    print(f"Discount: {discount_percent}% (-{money(discount_amount)})")
    print(f"Delivery: {money(delivery)}")
    print(f"Amount to pay: {money(final_total)}")
    if budget < final_total:
        print(f"Insufficient budget. Missing: {money(round(final_total - budget, 2))}")
        return None
    if not read_confirmation():
        print("Purchase cancelled. Cart and stock are unchanged.")
        return None

    # До этого места данные магазина не изменялись.
    # Создаём НОВЫЕ словари: старый чек не должен зависеть от будущих изменений.
    ordered_items = []
    for item in cart:
        product = find_product(products, item["product_id"])
        ordered_items.append({
            "product_id": product["id"],
            "name": product["name"],
            "price": product["price"],
            "quantity": item["quantity"],
            "line_total": product["price"] * item["quantity"],
        })

    order = {
        # История только пополняется: номера уникальны в пределах этого запуска.
        "order_id": 1001 + len(history),
        "customer": customer,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items": ordered_items,
        "subtotal": subtotal,
        "discount_percent": discount_percent,
        "discount": discount_amount,
        "delivery": delivery,
        "total": final_total,
        "budget": budget,
        "remaining": round(budget - final_total, 2),
        "status": "Completed",
    }
    for item in cart:
        product = find_product(products, item["product_id"])
        product["stock"] -= item["quantity"]
    history.append(order)
    cart.clear()
    print_receipt(order)
    return order


def show_history(history):
    if not history:
        print("No purchases yet.")
        return
    sales = 0
    discounts = 0
    for order in history:
        print_receipt(order)
        sales += order["total"]
        discounts += order["discount"]
    print(f"Completed orders: {len(history)}")
    print(f"Total sales: {money(round(sales, 2))}")
    print(f"Total discounts: {money(round(discounts, 2))}")


def main():
    while True:
        print("\n===== SMARTSHOP ONLINE STORE =====")
        print("1. Show products")
        print("2. Search products")
        print("3. Add product to cart")
        print("4. Remove product from cart")
        print("5. Show shopping cart")
        print("6. Recommend products")
        print("7. Checkout")
        print("8. Purchase history")
        print("0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            show_products(products)
        elif choice == "2":
            keyword = input("Search by name/category: ")
            if not keyword.strip():
                print("Please enter a search term.")
            else:
                show_products(search_products(products, keyword))
        elif choice == "3":
            product_id = read_positive_int("Product ID: ")
            quantity = read_positive_int("Quantity to add: ")
            add_to_cart(products, cart, product_id, quantity)
        elif choice == "4":
            product_id = read_positive_int("Product ID: ")
            quantity = read_positive_int("Quantity to remove: ")
            remove_from_cart(cart, product_id, quantity)
        elif choice == "5":
            show_cart(products, cart)
        elif choice == "6":
            budget = read_budget("Maximum price for ONE item in KZT: ")
            category = read_nonempty("Category (Electronics / Accessories / Education): ")
            recommendations = recommend_products(products, budget, category)
            if recommendations:
                print("Suitable products (price for one item, delivery not included):")
                show_products(recommendations)
            else:
                print("No suitable products found.")
        elif choice == "7":
            checkout(products, cart, history)
        elif choice == "8":
            show_history(history)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended. Data was stored in memory only.")
