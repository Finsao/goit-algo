"""Task 2: get_cats_info(path) -> list[dict]

Файл має формат:
id,name,age

Повертаємо:
[
  {"id": "...", "name": "...", "age": "..."},
  ...
]
"""

from __future__ import annotations

from typing import Dict, List


def get_cats_info(path: str) -> List[Dict[str, str]]:
    """Read cats info from file and return list of dicts."""
    cats: List[Dict[str, str]] = []

    try:
        with open(path, "r", encoding="utf-8") as f:
            for raw_line in f:
                line = raw_line.strip()
                if not line:
                    continue

                parts = line.split(",")
                if len(parts) != 3:
                    raise ValueError(f"Invalid line (expected 'id,name,age'): {line!r}")

                cat_id, name, age = parts
                cats.append({"id": cat_id, "name": name, "age": age})

    except FileNotFoundError:
        raise
    except OSError as e:
        raise OSError(f"Cannot read file: {path}") from e

    return cats


if __name__ == "__main__":
    # cats = get_cats_info("cats_file.txt")
    # print(cats)
    pass
