"""Учебное решение 6: повторный выбор товаров и подсчёт простой корзины."""

# Словарь связывает название товара с ценой одной штуки.
prices = {
    "mouse": 8000,
    "keyboard": 12000,
    "notebook": 2500
}
cart = []

print("Products: mouse = 8000, keyboard = 12000, notebook = 2500 KZT")
print("Enter a product name. Enter done to finish.")

while True:
    choice = input("Product: ").strip().lower()

    # Проверяем команду остановки до попытки добавить товар.
    if choice == "done":
        break

    if choice in prices:
        cart.append(choice)
        print("Added:", choice)
    else:
        # Неизвестный товар не добавляется; цикл продолжает спрашивать.
        print("Unknown product")

total = 0
for product_name in cart:
    # Повторное название означает ещё одну штуку и учитывается ещё раз.
    total += prices[product_name]

print("Cart:", cart)
print("Items:", len(cart))
print("Total:", total, "KZT")
