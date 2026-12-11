"""Восемь файловых проверок. Все файлы создаются только в TemporaryDirectory."""

from copy import deepcopy
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_helpers import assert_equal, assert_unchanged, run_checks
import starter as student


def case_save_unicode():
    names = ["Книга", "Mouse", "Книга", ""]
    before = deepcopy(names)
    with TemporaryDirectory() as folder:
        path = Path(folder) / "wishlist.json"
        result = student.save_wishlist(path, names)
        assert_equal(result, None)
        expected = '[\n  "Книга",\n  "Mouse",\n  "Книга",\n  ""\n]'
        # Последний перевод строки не меняет требуемого оформления JSON.
        assert_equal(path.read_text(encoding="utf-8").rstrip("\n"), expected)
    assert_unchanged(names, before, "список названий")


def case_load_unicode():
    with TemporaryDirectory() as folder:
        path = Path(folder) / "wishlist.json"
        path.write_text('["Книга", "Mouse", "Книга", ""]', encoding="utf-8")
        assert_equal(student.load_wishlist(str(path)), ["Книга", "Mouse", "Книга", ""])


def case_replace_with_empty():
    with TemporaryDirectory() as folder:
        path = Path(folder) / "wishlist.json"
        path.write_text('["Old product"]', encoding="utf-8")
        assert_equal(student.save_wishlist(str(path), []), None)
        assert_equal(path.read_text(encoding="utf-8").rstrip("\n"), "[]")
        assert_equal(student.load_wishlist(path), [])


def case_missing():
    with TemporaryDirectory() as folder:
        path = Path(folder) / "missing.json"
        assert_equal(student.load_wishlist(path), [])
        assert_equal(path.exists(), False)


def case_invalid_json():
    with TemporaryDirectory() as folder:
        path = Path(folder) / "broken.json"
        path.write_text("[broken", encoding="utf-8")
        before = path.read_bytes()
        assert_equal(student.load_wishlist(path), [])
        assert_unchanged(path.read_bytes(), before, "повреждённый файл")


def case_wrong_container():
    with TemporaryDirectory() as folder:
        path = Path(folder) / "object.json"
        path.write_text('{"name": "Mouse"}', encoding="utf-8")
        before = path.read_bytes()
        assert_equal(student.load_wishlist(path), [])
        assert_unchanged(path.read_bytes(), before, "файл с объектом")


def case_non_string_item():
    with TemporaryDirectory() as folder:
        path = Path(folder) / "mixed.json"
        path.write_text('["Mouse", 7]', encoding="utf-8")
        before = path.read_bytes()
        assert_equal(student.load_wishlist(path), [])
        assert_unchanged(path.read_bytes(), before, "файл со смешанным списком")


def case_read_does_not_rewrite():
    with TemporaryDirectory() as folder:
        path = Path(folder) / "formatted.json"
        path.write_text('  ["Mouse", "Mouse", ""]\n', encoding="utf-8")
        before = path.read_bytes()
        assert_equal(student.load_wishlist(path), ["Mouse", "Mouse", ""])
        assert_unchanged(path.read_bytes(), before, "байты прочитанного файла")


CASES = [
    ("Сохранение UTF-8, повторов и пустых строк", case_save_unicode),
    ("Чтение правильного списка строк", case_load_unicode),
    ("Сохранение заменяет старое содержимое", case_replace_with_empty),
    ("Отсутствующий файл не создаётся", case_missing),
    ("Повреждённый JSON не перезаписывается", case_invalid_json),
    ("JSON-объект вместо списка", case_wrong_container),
    ("В списке есть нестроковый элемент", case_non_string_item),
    ("Чтение сохраняет байты файла", case_read_does_not_rewrite),
]


if __name__ == "__main__":
    raise SystemExit(run_checks(CASES))
