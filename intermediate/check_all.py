"""Проверка основных заданий; --all добавляет два задания по желанию."""

import argparse
import os
from pathlib import Path
import subprocess
import sys


EXERCISES = [
    "01_inventory", "02_filter", "03_search", "04_cart_quantity",
    "05_receipt", "06_coupons", "07_delivery", "08_budget_basket",
    "09_sales", "10_restock", "11_wishlist_json", "12_price_changes",
]


def main():
    parser = argparse.ArgumentParser(description="Проверить задания SmartShop: уровень 2.")
    parser.add_argument("--all", action="store_true", help="Добавить задания 11 и 12.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    folders = EXERCISES if args.all else EXERCISES[:10]
    environment = os.environ.copy()
    environment["PYTHONIOENCODING"] = "utf-8"
    completed = 0

    for folder in folders:
        print(f"\n===== {folder} =====", flush=True)
        try:
            result = subprocess.run(
                [sys.executable, str(root / folder / "check.py")],
                cwd=root,
                capture_output=True,
                text=True,
                encoding="utf-8",
                env=environment,
                timeout=15,
            )
        except subprocess.TimeoutExpired:
            print("ERROR | Проверка заняла больше 15 секунд. Проверь условия завершения циклов.")
            continue
        print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, end="")
        if result.returncode == 0:
            completed += 1

    print(f"\nПолностью прошли проверку: {completed} из {len(folders)} заданий.")
    print("Проверки помогают найти ошибки; объяснение кода и отчёт оценивает преподаватель.")
    return 0 if completed == len(folders) else 1


if __name__ == "__main__":
    raise SystemExit(main())
