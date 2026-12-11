"""Фильтр товаров: диапазон включает обе границы."""

# Каталог самостоятельный: его ID отличаются от полного SmartShop.
products = [
    {"id": 1, "name": "Mouse", "price": 8000, "stock": 5, "category": "Accessories"},
    {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
    {"id": 3, "name": "Notebook", "price": 2500, "stock": 10, "category": "Education"},
    {"id": 4, "name": "Backpack", "price": 20000, "stock": 2, "category": "Education"},
    {"id": 5, "name": "Headphones", "price": 15000, "stock": 0, "category": "Electronics"},
    {"id": 6, "name": "USB Cable", "price": 3000, "stock": 8, "category": "Accessories"},
]


def filter_products(products, min_price, max_price, category):
    """Верни новый список товаров по правилам диапазона, категории и наличия."""
    # TODO: проверь границы и категорию, затем отфильтруй каталог.
    # Сохрани порядок, все поля товаров и исходные данные.
    raise NotImplementedError("Реализуй filter_products(...).")


if __name__ == "__main__":
    try:
        result = filter_products(products, 3000, 8000, "Accessories")
        print("IDs:", [product["id"] for product in result])
    except NotImplementedError as error:
        print("Шаблон ещё не решён:", error)
        print("Открой README.md, заполни TODO и затем запусти check.py.")
