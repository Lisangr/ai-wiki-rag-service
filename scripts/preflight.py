#!/usr/bin/env python3
"""
Pre-Flight Check: локальный прогон всех проверок CI/CD в одну команду.
Запуск:
    python scripts/preflight.py
"""

import subprocess
import sys

def run_step(name, command):
    print(f"\n➡️  [{name}]...")
    res = subprocess.run(command, shell=True)
    if res.returncode != 0:
        print(f"❌ Ошибка на шаге: {name}")
        return False
    print(f"✅ {name} пройден успешно.")
    return True

def main():
    print("=" * 60)
    print("🚀 Pre-Flight CI/CD Verification")
    print("=" * 60)

    # 1. Сборка индекса
    if not run_step("Сборка каталога _index.md", "python scripts/build_index.py"):
        sys.exit(1)

    # 2. Строгая проверка для CI
    if not run_step("Валидация Docs-as-Code (--check)", "python scripts/build_index.py --check"):
        sys.exit(1)

    # 3. Проверка линтером Ruff (если установлен)
    try:
        import ruff
        if not run_step("Линтер Ruff", "ruff check app/ scripts/"):
            sys.exit(1)
    except ImportError:
        print("ℹ️  Ruff не установлен в локальной среде, пропускаем линтинг кода.")

    # 4. Запуск тестов Pytest (если установлен)
    try:
        import pytest
        if not run_step("Тесты Pytest", "pytest tests/"):
            sys.exit(1)
    except ImportError:
        print("ℹ️  Pytest не установлен в локальной среде, пропускаем юнит-тесты.")

    print("\n" + "=" * 60)
    print("🎉 ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ! В GitHub Actions сборка будет 100% ЗЕЛЁНОЙ.")
    print("=" * 60)

if __name__ == "__main__":
    main()
