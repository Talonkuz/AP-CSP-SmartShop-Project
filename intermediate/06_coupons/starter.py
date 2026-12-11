"""Задание 6. Автоматическая скидка и промокоды с условиями."""


def calculate_offer(subtotal, code, is_first_order):
    # TODO 1: Определи автоматический процент по исходной сумме.
    # TODO 2: Убери пробелы по краям кода и приведи его к одному регистру.
    # TODO 3: Проверь сумму для STUDENT10 и сумму/первую покупку для WELCOME15.
    # TODO 4: Выбери больший процент, не складывай проценты.
    # TODO 5: Верни percent, discount, total_after_discount; округли деньги до 2 знаков.
    raise NotImplementedError("Допиши calculate_offer по README задания 6.")


if __name__ == "__main__":
    try:
        print(calculate_offer(20000, " welcome15 ", True))
        print(calculate_offer(20000, "WELCOME15", False))
        print(calculate_offer(100000, "STUDENT10", False))
    except NotImplementedError as error:
        print("TODO:", error)
        print("После выполнения запусти: python 06_coupons/check.py")
