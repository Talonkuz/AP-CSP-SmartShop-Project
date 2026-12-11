"""Готовые помощники проверки. Для решения заданий менять их не требуется."""


def sample_products():
    """Каждый вызов создаёт новый каталог для независимой проверки."""
    return [
        {"id": 1, "name": "Mouse", "price": 8000, "stock": 5, "category": "Accessories"},
        {"id": 2, "name": "Keyboard", "price": 12000, "stock": 3, "category": "Accessories"},
        {"id": 3, "name": "Notebook", "price": 2500, "stock": 10, "category": "Education"},
        {"id": 4, "name": "Backpack", "price": 20000, "stock": 2, "category": "Education"},
        {"id": 5, "name": "Headphones", "price": 15000, "stock": 0, "category": "Electronics"},
        {"id": 6, "name": "USB Cable", "price": 3000, "stock": 8, "category": "Accessories"},
    ]


def sample_orders():
    """Готовые учебные заказы; отменённый заказ не считается продажей."""
    return [
        {"order_id": 1001, "status": "Completed", "total": 18000, "discount": 2000},
        {"order_id": 1002, "status": "Cancelled", "total": 50000, "discount": 5000},
        {"order_id": 1003, "status": "Completed", "total": 8500, "discount": 0},
        {"order_id": 1004, "status": "Completed", "total": 13500, "discount": 1500},
    ]


def assert_equal(actual, expected):
    if isinstance(expected, bool) and type(actual) is not bool:
        raise AssertionError(f"Нужен bool {expected!r}; получено {actual!r} ({type(actual).__name__}).")
    if actual != expected:
        raise AssertionError(f"Ожидалось: {expected!r}\nПолучено: {actual!r}")


def assert_unchanged(actual, expected, label="данные"):
    if actual != expected:
        raise AssertionError(f"Изменились {label}, которые нужно было сохранить.\nДо: {expected!r}\nПосле: {actual!r}")


def run_checks(cases):
    """PASS — работает; TODO — ещё не реализовано; FAIL/ERROR — нужно исправить."""
    passed = pending = failed = 0
    for name, check in cases:
        try:
            check()
        except NotImplementedError as error:
            pending += 1
            print(f"TODO | {name}: {error}")
        except AssertionError as error:
            failed += 1
            print(f"FAIL | {name}: {error}")
        except Exception as error:
            failed += 1
            print(f"ERROR | {name}: {type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"PASS | {name}")

    print(f"\nПроверок: {len(cases)}; PASS: {passed}; TODO: {pending}; ошибок: {failed}.")
    if pending:
        print("Заполни TODO в starter.py, сохрани файл и запусти проверку снова.")
    return 0 if cases and passed == len(cases) else 1
