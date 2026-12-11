"""Задание 5. Создай чек как словарь с позициями, суммой и количеством."""

products = [
    {"id": 1, "name": "Mouse", "price": 8000, "stock": 5, "category": "Accessories"},
    {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
    {"id": 3, "name": "Notebook", "price": 2500, "stock": 10, "category": "Education"},
    {"id": 4, "name": "Backpack", "price": 20000, "stock": 2, "category": "Education"},
    {"id": 5, "name": "Headphones", "price": 15000, "stock": 0, "category": "Electronics"},
    {"id": 6, "name": "USB Cable", "price": 3000, "stock": 8, "category": "Accessories"},
]
cart = [
    {"product_id": 1, "quantity": 2},
    {"product_id": 3, "quantity": 3},
]


def make_receipt(products, cart):
    # TODO 1: Подготовь новый список строк чека и два накопителя.
    # TODO 2: Для каждой строки корзины найди товар с нужным ID.
    # TODO 3: Создай НОВЫЙ словарь позиции с пятью полями из README.
    # TODO 4: Накопи общую стоимость и количество всех единиц.
    # TODO 5: Верни словарь с ключами lines, subtotal, item_count.
    raise NotImplementedError("Допиши make_receipt по README задания 5.")


if __name__ == "__main__":
    try:
        receipt = make_receipt(products, cart)
        print(receipt)
    except NotImplementedError as error:
        print("TODO:", error)
        print("После выполнения запусти: python 05_receipt/check.py")
