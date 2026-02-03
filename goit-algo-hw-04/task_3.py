"""Task 3 (optional): Directory tree visualizer using pathlib + colorama.

Usage:
    python task_3.py /absolute/path/to/dir
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterable

from colorama import Fore, Style, init


def iter_children_sorted(path: Path) -> Iterable[Path]:
    """Yield children sorted: directories first, then files."""
    children = list(path.iterdir())
    children.sort(key=lambda p: (p.is_file(), p.name.lower()))
    return children


def print_tree(root: Path, prefix: str = "") -> None:
    """Recursively print directory structure."""
    children = list(iter_children_sorted(root))
    for idx, child in enumerate(children):
        is_last = idx == len(children) - 1
        branch = "└── " if is_last else "├── "
        next_prefix = prefix + ("    " if is_last else "│   ")

        if child.is_dir():
            print(prefix + branch + Fore.CYAN + child.name + Style.RESET_ALL)
            print_tree(child, next_prefix)
        else:
            print(prefix + branch + Fore.GREEN + child.name + Style.RESET_ALL)


def main() -> int:
    init(autoreset=True)

    if len(sys.argv) < 2:
        print("Usage: python task_3.py /absolute/path/to/dir")
        return 1

    target = Path(sys.argv[1])

    try:
        if not target.exists():
            print(Fore.RED + f"Path does not exist: {target}" + Style.RESET_ALL)
            return 1
        if not target.is_dir():
            print(Fore.RED + f"Path is not a directory: {target}" + Style.RESET_ALL)
            return 1

        print(Fore.CYAN + f"📦 {target.name}" + Style.RESET_ALL)
        print_tree(target)

    except PermissionError:
        print(Fore.RED + "Permission denied while reading directory." + Style.RESET_ALL)
        return 1
    except OSError as e:
        print(Fore.RED + f"OS error: {e}" + Style.RESET_ALL)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
