"""Учебное решение 2: скидка 5% от 20000 KZT. Ввод — целое число >= 0."""

subtotal = int(input("Subtotal in KZT: "))

# Ровно 20000 тоже получает скидку, поэтому используется >=.
if subtotal >= 20000:
    discount_percent = 5
else:
    discount_percent = 0

# Сначала переводим процент в деньги, затем вычитаем эти деньги.
discount_amount = subtotal * discount_percent / 100
final_total = subtotal - discount_amount

print("Discount:", discount_percent, "%")
print("Discount amount:", discount_amount, "KZT")
print("To pay:", final_total, "KZT")
