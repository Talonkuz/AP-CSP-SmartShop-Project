"""Задание 9. Заполни TODO и получи итоги только завершённых заказов."""

orders = [
    {"order_id": 1001, "status": "Completed", "total": 18000, "discount": 2000},
    {"order_id": 1002, "status": "Cancelled", "total": 50000, "discount": 5000},
    {"order_id": 1003, "status": "Completed", "total": 8500, "discount": 0},
    {"order_id": 1004, "status": "Completed", "total": 13500, "discount": 1500},
]


def sales_summary(orders):
    """Верни completed_count, revenue, discount_total и average_order в словаре."""
    # TODO: Считай только статус точно "Completed".
    # Используй счётчик и суммы; среднее рассчитывай после цикла.
    # Если подходящих заказов нет, все четыре значения должны быть 0.
    # Денежные результаты округли до двух знаков. Заказы не изменяй.
    raise NotImplementedError("Допиши sales_summary по шагам из README.md.")


if __name__ == "__main__":
    try:
        print(sales_summary(orders))
    except NotImplementedError as error:
        print("Задание ещё не закончено:", error)
