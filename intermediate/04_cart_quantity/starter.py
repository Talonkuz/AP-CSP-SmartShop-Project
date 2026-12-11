"""Изменение корзины: новое количество заменяет старое."""

# Каталог самостоятельный: его ID отличаются от полного SmartShop.
products = [
    {"id": 1, "name": "Mouse", "price": 8000, "stock": 5, "category": "Accessories"},
    {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
    {"id": 3, "name": "Notebook", "price": 2500, "stock": 10, "category": "Education"},
    {"id": 4, "name": "Backpack", "price": 20000, "stock": 2, "category": "Education"},
    {"id": 5, "name": "Headphones", "price": 15000, "stock": 0, "category": "Electronics"},
    {"id": 6, "name": "USB Cable", "price": 3000, "stock": 8, "category": "Accessories"},
]


def set_cart_quantity(products, cart, product_id, new_quantity):
    """Измени корзину по контракту README и верни True либо False."""
    # TODO: сначала проверь ID, тип количества, его значение и склад.
    # Затем замени/добавь/удали одну строку либо верни отказ без изменений.
    # Склад не меняй; новое количество не прибавляется к старому.
    raise NotImplementedError("Реализуй set_cart_quantity(...).")


if __name__ == "__main__":
    try:
        cart = [{"product_id": 1, "quantity": 2}]
        changed = set_cart_quantity(products, cart, 1, 4)
        print("Changed:", changed)
        print("Cart:", cart)
        print("Stock:", products[0]["stock"])
    except NotImplementedError as error:
        print("Шаблон ещё не решён:", error)
        print("Открой README.md, заполни TODO и затем запусти check.py.")
