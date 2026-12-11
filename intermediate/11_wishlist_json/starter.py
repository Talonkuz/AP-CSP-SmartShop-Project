"""Дополнительное задание 11. Сохранение и чтение списка желаний."""

import json
from pathlib import Path


def save_wishlist(filename, names):
    """Запиши список строк в UTF-8 JSON, заменив содержимое выбранного файла."""
    # TODO: Сохрани names с ensure_ascii=False и indent=2.
    # Порядок, повторения и пустые строки нужно сохранить. Результат функции None.
    raise NotImplementedError("Допиши save_wishlist по шагам из README.md.")


def load_wishlist(filename):
    """Прочитай список строк. Отсутствие, плохой JSON или неверная структура -> []."""
    # TODO: Прочитай UTF-8 JSON, обработай указанные в README ошибки.
    # Проверь список и тип каждого элемента. Во время загрузки файл не изменяй.
    raise NotImplementedError("Допиши load_wishlist по шагам из README.md.")


if __name__ == "__main__":
    filename = Path(__file__).with_name("wishlist.json")
    names = ["Книга", "Mouse", "Книга", ""]
    print("После заполнения TODO этот пример заменит учебный файл:", filename)
    try:
        save_wishlist(filename, names)
        print("Прочитано:", load_wishlist(filename))
    except NotImplementedError as error:
        print("Задание ещё не закончено:", error)
