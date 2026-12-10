"""Учебное решение 1: чек на один товар. Количество — положительное целое."""

product_name = "Mouse"
price = 8000

# input возвращает текст. Для количества нужен int, чтобы считать числа.
name = input("Customer name: ").strip()
quantity = int(input("Quantity: "))

# Итог вычисляется по данным пользователя.
total = price * quantity

print("Customer:", name)
print("Product:", product_name)
print("Quantity:", quantity)
print("Total:", total, "KZT")
