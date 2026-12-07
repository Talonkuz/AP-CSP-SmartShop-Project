"""Задание 4. Функция возвращает стоимость доставки, а не печатает её."""


def calculate_delivery(total):
    # TODO: total == 0 -> 0; 0 < total < 30000 -> 1500; total >= 30000 -> 0.
    # total в этой задаче — неотрицательная сумма ДО скидок.
    # Замени pass условиями и return.
    pass


# Готовые проверочные вызовы. После заполнения функции ожидаются 0, 1500, 0.
if __name__ == "__main__":
    print("Subtotal 0 -> delivery:", calculate_delivery(0))
    print("Subtotal 29999 -> delivery:", calculate_delivery(29999))
    print("Subtotal 30000 -> delivery:", calculate_delivery(30000))
