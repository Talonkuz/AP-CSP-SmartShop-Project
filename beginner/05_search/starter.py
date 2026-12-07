"""Задание 5. Поиск части названия без учёта регистра и крайних пробелов."""

names = ["Laptop", "Headphones", "Keyboard", "Mouse"]


def search_names(names, keyword):
    results = []

    # TODO 1: Убери пробелы по краям keyword и переведи его в нижний регистр.
    # TODO 2: Если запрос пустой, верни пустой results.
    # TODO 3: Перебери все названия; подходящие добавляй в results.
    # TODO 4: Возвращай готовый results после обхода всего списка.

    return results


if __name__ == "__main__":
    keyword = input("Search: ")
    matches = search_names(names, keyword)
    print("Found:", matches)
