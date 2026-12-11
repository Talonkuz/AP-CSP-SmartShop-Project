"""Задание 7. Доставка: зона, сумма заказа и срочность."""


def delivery_cost(subtotal, zone, express):
    # TODO 1: Нормализуй зону; проверь неизвестную зону и отрицательную сумму.
    # TODO 2: Для корректного пустого заказа верни 0.
    # TODO 3: Определи базовую доставку для city / suburb / remote.
    # TODO 4: Примени правило бесплатной базы для city и suburb.
    # TODO 5: При express добавь надбавку к базе и верни число.
    raise NotImplementedError("Допиши delivery_cost по README задания 7.")


if __name__ == "__main__":
    try:
        print("City, usual:", delivery_cost(10000, "city", False))
        print("City, express:", delivery_cost(30000, " CITY ", True))
        print("Remote, usual:", delivery_cost(30000, "remote", False))
    except NotImplementedError as error:
        print("TODO:", error)
        print("После выполнения запусти: python 07_delivery/check.py")
