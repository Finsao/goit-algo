"""Task 4: Console assistant bot (CLI).

Команди:
- hello -> "How can I help you?"
- add <name> <phone> -> додає контакт
- change <name> <phone> -> змінює телефон
- phone <name> -> показує телефон
- all -> показує всі контакти
- close / exit -> вихід
"""

from __future__ import annotations

from typing import Dict, List, Tuple


def parse_input(user_input: str) -> Tuple[str, List[str]]:
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.lower(), args


def add_contact(args: List[str], contacts: Dict[str, str]) -> str:
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args: List[str], contacts: Dict[str, str]) -> str:
    name, phone = args
    if name not in contacts:
        return "Contact not found."
    contacts[name] = phone
    return "Contact updated."


def show_phone(args: List[str], contacts: Dict[str, str]) -> str:
    if not args:
        return "Enter user name."
    name = args[0]
    if name not in contacts:
        return "Contact not found."
    return contacts[name]


def show_all(_: List[str], contacts: Dict[str, str]) -> str:
    if not contacts:
        return "No contacts yet."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main() -> None:
    contacts: Dict[str, str] = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            try:
                print(add_contact(args, contacts))
            except (ValueError, IndexError):
                print("Give me name and phone please.")
        elif command == "change":
            try:
                print(change_contact(args, contacts))
            except (ValueError, IndexError):
                print("Give me name and phone please.")
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(args, contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
