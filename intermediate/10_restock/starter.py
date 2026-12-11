"""Задание 10. Составь план пополнения, не изменяя реальный склад."""

# Независимый учебный каталог уровня 2: его ID отличаются от большого SmartShop.
products = [
    {"id": 1, "name": "Mouse", "price": 8000, "stock": 5, "category": "Accessories"},
    {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
    {"id": 3, "name": "Notebook", "price": 2500, "stock": 10, "category": "Education"},
    {"id": 4, "name": "Backpack", "price": 20000, "stock": 2, "category": "Education"},
    {"id": 5, "name": "Headphones", "price": 15000, "stock": 0, "category": "Electronics"},
    {"id": 6, "name": "USB Cable", "price": 3000, "stock": 8, "category": "Accessories"},
]


def restock_plan(products, target):
    """Верни новые строки {product_id, name, to_order}, сначала самые большие."""
    # TODO: При target <= 0 верни пустой список.
    # Найди товары ниже цели и вычисли, сколько им не хватает.
    # Создавай новые словари плана; сортируй план, а не исходный каталог.
    # Равные количества должны сохранить взаимный порядок. stock не изменяй.
    raise NotImplementedError("Допиши restock_plan по шагам из README.md.")


if __name__ == "__main__":
    try:
        print(restock_plan(products, 5))
    except NotImplementedError as error:
        print("Задание ещё не закончено:", error)
