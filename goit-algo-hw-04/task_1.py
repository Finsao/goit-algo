"""Task 1: total_salary(path) -> (total, average)

Файл має формат:
Name Surname,3000
Other Dev,2000

Повертаємо кортеж (total, average).
Обробляємо помилки читання/відсутності файлу.
"""

from __future__ import annotations

from typing import Tuple


def total_salary(path: str) -> Tuple[int, float]:
    """Read salaries from file and return total and average."""
    total = 0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as f:
            for raw_line in f:
                line = raw_line.strip()
                if not line:
                    continue

                try:
                    _, salary_str = line.split(",", 1)
                except ValueError as e:
                    raise ValueError(f"Invalid line (expected 'name,salary'): {line!r}") from e

                try:
                    salary = int(salary_str)
                except ValueError as e:
                    raise ValueError(f"Invalid salary value: {salary_str!r}") from e

                total += salary
                count += 1

    except FileNotFoundError:
        raise
    except OSError as e:
        raise OSError(f"Cannot read file: {path}") from e

    average = total / count if count else 0.0
    return total, average


if __name__ == "__main__":
    # total, avg = total_salary("salary_file.txt")
    # print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {avg}")
    pass
