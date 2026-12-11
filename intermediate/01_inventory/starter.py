"""Сводка склада: самостоятельный учебный каталог уровня 2."""

# Каталог самостоятельный: его ID отличаются от полного SmartShop.
products = [
    {"id": 1, "name": "Mouse", "price": 8000, "stock": 5, "category": "Accessories"},
    {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
    {"id": 3, "name": "Notebook", "price": 2500, "stock": 10, "category": "Education"},
    {"id": 4, "name": "Backpack", "price": 20000, "stock": 2, "category": "Education"},
    {"id": 5, "name": "Headphones", "price": 15000, "stock": 0, "category": "Electronics"},
    {"id": 6, "name": "USB Cable", "price": 3000, "stock": 8, "category": "Accessories"},
]


def inventory_summary(products):
    """Верни словарь из четырёх итогов; точные ключи указаны в README."""
    # TODO: посчитай виды товаров, доступные виды, единицы и стоимость склада.
    # Каталог не меняй. Результат нужно вернуть после обхода.
    raise NotImplementedError("Реализуй inventory_summary(products).")


if __name__ == "__main__":
    try:
        result = inventory_summary(products)
        print(result)
    except NotImplementedError as error:
        print("Шаблон ещё не решён:", error)
        print("Открой README.md, заполни TODO и затем запусти check.py.")
