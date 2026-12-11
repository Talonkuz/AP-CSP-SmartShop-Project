"""Задание 8. Подбор покупок по правилу: сначала самые дешёвые."""

products = [
    {"id": 1, "name": "Mouse", "price": 8000, "stock": 5, "category": "Accessories"},
    {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
    {"id": 3, "name": "Notebook", "price": 2500, "stock": 10, "category": "Education"},
    {"id": 4, "name": "Backpack", "price": 20000, "stock": 2, "category": "Education"},
    {"id": 5, "name": "Headphones", "price": 15000, "stock": 0, "category": "Electronics"},
    {"id": 6, "name": "USB Cable", "price": 3000, "stock": 8, "category": "Accessories"},
]


def build_budget_basket(products, budget):
    # TODO 1: Отрицательный бюджет -> None.
    # TODO 2: Подготовь отдельный список доступных товаров и отсортируй по цене.
    # TODO 3: Перебери его и добавляй одну штуку, если хватает остатка бюджета.
    # TODO 4: В items создавай новые словари product_id / name / price.
    # TODO 5: Верни items, total, remaining. Исходный каталог и склад не меняй.
    raise NotImplementedError("Допиши build_budget_basket по README задания 8.")


if __name__ == "__main__":
    try:
        print(build_budget_basket(products, 15000))
        print(build_budget_basket(products, 26000))
    except NotImplementedError as error:
        print("TODO:", error)
        print("После выполнения запусти: python 08_budget_basket/check.py")
