"""Учебное решение 5: поиск части названия с сохранением исходного каталога."""

names = ["Laptop", "Headphones", "Keyboard", "Mouse"]


def search_names(names, keyword):
    results = []
    keyword = keyword.strip().lower()

    # Пустая строка входит в любое название, поэтому обрабатываем её отдельно.
    if not keyword:
        return results

    for name in names:
        if keyword in name.lower():
            # В результат добавляем исходное название с его обычным регистром.
            results.append(name)

    # Возвращаем список после проверки всех названий.
    return results


if __name__ == "__main__":
    keyword = input("Search: ")
    matches = search_names(names, keyword)
    print("Found:", matches)
