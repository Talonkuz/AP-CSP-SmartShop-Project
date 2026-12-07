"""Задание 6. Простая корзина: одна строка ввода означает одну штуку товара."""

# Готовый словарь: ключ — название, значение — цена одной штуки.
prices = {
    "mouse": 8000,
    "keyboard": 12000,
    "notebook": 2500
}

cart = []

print("Products: mouse = 8000, keyboard = 12000, notebook = 2500 KZT")
print("Enter a product name. Enter done to finish.")

# TODO 1: Напиши while True и внутри него спрашивай название товара.
# TODO 2: Убери крайние пробелы и переведи ввод в маленькие буквы.
# TODO 3: Если введено done, заверши цикл с помощью break.
# TODO 4: Если название есть в prices, добавь его в cart.
# TODO 5: Иначе напиши Unknown product и продолжай спрашивать.

total = 0

# TODO 6: После завершения ввода перебери cart и сложи цены выбранных товаров.
# Цену можно получить по названию: prices[product_name].

print("Cart:", cart)
print("Items:", len(cart))
print("Total:", total, "KZT")
