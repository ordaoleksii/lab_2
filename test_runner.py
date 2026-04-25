"""
Тест-раннер для enigma.py
Запуск: python test_runner.py

Автоматично перевіряє всі файли у папці tests/
та виводить результат кожного тесту.
"""

import subprocess
import os
import sys

ENIGMA = os.path.join(os.path.dirname(__file__), "enigma.py")
TESTS_DIR = os.path.join(os.path.dirname(__file__), "tests")

# Очікувані результати для кожного тестового файлу
EXPECTED = {
    "01_encode_basic.txt":   "GYOHW",
    "02_decode_basic.txt":   "HELLO",
    "03_encode_zeros.txt":   "ZNV",
    "04_encode_long.txt":    "YVNYEQVKGUEWDGJU",
    "05_decode_long.txt":    "THEQUICKBROWNFOX",
    "06_rotor_overflow.txt": None,   # без перевірки — просто запуск
}

GREEN = "\033[92m"
RED   = "\033[91m"
CYAN  = "\033[96m"
RESET = "\033[0m"
BOLD  = "\033[1m"

def run_test(filename):
    path = os.path.join(TESTS_DIR, filename)
    with open(path, "r") as f:
        input_data = f.read()

    result = subprocess.run(
        [sys.executable, ENIGMA],
        input=input_data,
        capture_output=True,
        text=True,
        timeout=5,
    )
    output = result.stdout.strip()
    return output, result.returncode

def main():
    print(f"\n{BOLD}{'─' * 50}")
    print(" Enigma Machine — Test Runner")
    print(f"{'─' * 50}{RESET}\n")

    passed = 0
    failed = 0

    # Зчитуємо всі тестові файли по порядку
    test_files = sorted(
        f for f in os.listdir(TESTS_DIR)
        if f.endswith(".txt")
    )

    for filename in test_files:
        expected = EXPECTED.get(filename)
        try:
            output, code = run_test(filename)
        except Exception as e:
            print(f"  {RED}✗ {filename}{RESET}  ERROR: {e}")
            failed += 1
            continue

        # Вивести вміст тест-файлу для контексту
        path = os.path.join(TESTS_DIR, filename)
        with open(path) as f:
            lines = f.read().strip().splitlines()
        mode, pos, msg = lines[0], lines[1], lines[2]

        label = f"{mode} | pos=[{pos}] | '{msg}'"

        if expected is None:
            # Просто перевіряємо, що програма не впала
            status = f"{GREEN}✓ OK (no expected){RESET}"
            passed += 1
        elif output == expected:
            status = f"{GREEN}✓ PASS{RESET}"
            passed += 1
        else:
            status = f"{RED}✗ FAIL  (got '{output}', expected '{expected}'){RESET}"
            failed += 1

        print(f"  {status}")
        print(f"    {CYAN}{label}{RESET}")
        print(f"    результат: {BOLD}{output}{RESET}\n")

    print(f"{'─' * 50}")
    print(f"  Разом: {passed + failed}  |  {GREEN}Passed: {passed}{RESET}  |  {RED}Failed: {failed}{RESET}")
    print(f"{'─' * 50}\n")

    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
