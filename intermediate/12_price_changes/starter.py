"""Дополнительное задание 12. Сравни цены одинаковых ID в двух каталогах."""

# Небольшие фрагменты независимого каталога уровня 2.
old_products = [
    {"id": 1, "name": "Mouse", "price": 8000, "stock": 5, "category": "Accessories"},
    {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
    {"id": 3, "name": "Notebook", "price": 2500, "stock": 10, "category": "Education"},
]
new_products = [
    {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
    {"id": 1, "name": "Mouse", "price": 7200, "stock": 5, "category": "Accessories"},
    {"id": 4, "name": "Backpack", "price": 20000, "stock": 2, "category": "Education"},
    {"id": 3, "name": "Notebook", "price": 3000, "stock": 10, "category": "Education"},
]


def compare_prices(old_products, new_products):
    """Верни новые строки только для общих ID с изменившейся ценой."""
    # TODO: Обходи новые товары; ищи прежнюю карточку по ID.
    # Считай change = новая цена - старая; процент считай от старой цены.
    # Сохраняй новое имя, порядок нового каталога и оба исходных каталога.
    # Поля результата: product_id, name, old_price, new_price, change, percent.
    raise NotImplementedError("Допиши compare_prices по шагам из README.md.")


if __name__ == "__main__":
    try:
        print(compare_prices(old_products, new_products))
    except NotImplementedError as error:
        print("Задание ещё не закончено:", error)
