"""Учебное решение 4: функция стоимости доставки для суммы total >= 0."""


def calculate_delivery(total):
    # Пустая корзина не должна получать платную доставку.
    if total == 0:
        return 0
    elif total < 30000:
        return 1500
    else:
        return 0


# При импорте для тестов эти демонстрационные вызовы не выполняются.
if __name__ == "__main__":
    print("Subtotal 0 -> delivery:", calculate_delivery(0))
    print("Subtotal 29999 -> delivery:", calculate_delivery(29999))
    print("Subtotal 30000 -> delivery:", calculate_delivery(30000))
