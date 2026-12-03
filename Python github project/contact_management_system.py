"""Contact Management System - PS 8 (Programming Fundamentals using Python).

A console application that stores contacts as dictionaries inside a list and
supports Create, Read, Update and Delete operations with phone validation.

Author: Zaid Shafqut (RU-26-02560)
"""

import sys

PHONE_LENGTH = 10
MENU_OPTIONS = (
    "Add Contact",
    "View All Contacts",
    "Search Contact",
    "Update Contact",
    "Delete Contact",
    "Exit",
)


def is_valid_phone(phone: str) -> bool:
    """Return True when the phone is exactly ten digits."""
    phone = phone.strip()
    return len(phone) == PHONE_LENGTH and phone.isdigit()


def find_matches(contacts: list[dict[str, str]], name: str) -> list[dict[str, str]]:
    """Find contacts by exact name first, then by a case-insensitive partial match."""
    query = name.strip().lower()
    if not query:
        return []
    exact = [c for c in contacts if c["name"].strip().lower() == query]
    if exact:
        return exact
    return [c for c in contacts if query in c["name"].lower()]


def phone_exists(
    contacts: list[dict[str, str]], phone: str, exclude: dict[str, str] | None = None
) -> bool:
    """Return True when another contact already uses this phone number."""
    return any(c is not exclude and c["phone"] == phone.strip() for c in contacts)


def format_contact(contact: dict[str, str]) -> str:
    """Format one contact for display."""
    return f"{contact['name']} | {contact['phone']} | {contact['email']}"


def add_contact(
    contacts: list[dict[str, str]], name: str, phone: str, email: str = ""
) -> tuple[bool, str]:
    """Create a new contact after validating the phone and checking duplicates."""
    name = name.strip()
    phone = phone.strip()
    email = email.strip()

    if not is_valid_phone(phone):
        return False, "Invalid phone number. Enter exactly 10 digits."
    if phone_exists(contacts, phone):
        return False, "Contact with this number already exists."

    contacts.append({"name": name, "phone": phone, "email": email})
    return True, f"Contact added: {name} | {phone}"


def view_contacts(contacts: list[dict[str, str]]) -> tuple[bool, str]:
    """Return every stored contact in a simple table."""
    if not contacts:
        return False, "No contacts found."
    lines = [f"{'Name':<20} | {'Phone':<10} | Email", "-" * 50]
    lines.extend(
        f"{c['name']:<20} | {c['phone']:<10} | {c['email']}" for c in contacts
    )
    return True, "\n".join(lines)


def search_contacts(contacts: list[dict[str, str]], query: str) -> tuple[bool, str]:
    """Search contacts by full or partial name."""
    matches = find_matches(contacts, query)
    if not matches:
        return False, f"No contact found for '{query.strip()}'."
    return True, "\n".join(format_contact(c) for c in matches)


def update_contact(
    contacts: list[dict[str, str]],
    name: str,
    new_phone: str = "",
    new_email: str = "",
) -> tuple[bool, str]:
    """Update the phone and/or email of an existing contact."""
    matches = find_matches(contacts, name)
    if not matches:
        return False, f"Contact '{name.strip()}' not found."
    if len(matches) > 1:
        return False, "Multiple contacts matched. Please enter the exact name."

    contact = matches[0]
    new_phone = new_phone.strip()
    new_email = new_email.strip()
    messages: list[str] = []

    if new_phone:
        if not is_valid_phone(new_phone):
            return False, "Invalid phone number. Enter exactly 10 digits."
        if phone_exists(contacts, new_phone, exclude=contact):
            return False, "Contact with this number already exists."
        contact["phone"] = new_phone
        messages.append(f"Phone updated: {new_phone}")

    if new_email:
        contact["email"] = new_email
        messages.append(f"Email updated: {new_email}")

    if not messages:
        return False, "No changes entered. Contact not updated."
    return True, "\n".join(messages)


def delete_contact(contacts: list[dict[str, str]], name: str) -> tuple[bool, str]:
    """Delete one contact by name."""
    matches = find_matches(contacts, name)
    if not matches:
        return False, f"Contact '{name.strip()}' not found."
    if len(matches) > 1:
        return False, "Multiple contacts matched. Please enter the exact name."

    contact = matches[0]
    contacts.remove(contact)
    return True, f"Contact '{contact['name']}' deleted. Total contacts: {len(contacts)}"


def print_menu() -> None:
    """Display the main menu."""
    print("\n" + "=" * 40)
    print("      CONTACT MANAGEMENT SYSTEM")
    print("=" * 40)
    for number, label in enumerate(MENU_OPTIONS, start=1):
        print(f"{number}. {label}")
    print("=" * 40)


def read_choice() -> str:
    """Read and validate the menu choice."""
    while True:
        raw = input("Enter choice (1-6): ").strip()
        if raw.isdigit() and 1 <= int(raw) <= len(MENU_OPTIONS):
            return raw
        print("Invalid choice. Enter a number from 1 to 6.")


def main() -> None:
    """Run the interactive console application."""
    contacts: list[dict[str, str]] = []

    while True:
        print_menu()
        choice = read_choice()

        if choice == "1":
            success, message = add_contact(
                contacts,
                input("Enter name: "),
                input("Enter phone: "),
                input("Enter email (optional): "),
            )
        elif choice == "2":
            success, message = view_contacts(contacts)
        elif choice == "3":
            success, message = search_contacts(contacts, input("Enter name to search: "))
        elif choice == "4":
            success, message = update_contact(
                contacts,
                input("Enter name to update: "),
                input("New phone (leave blank to keep): "),
                input("New email (leave blank to keep): "),
            )
        elif choice == "5":
            success, message = delete_contact(contacts, input("Enter name to delete: "))
        else:
            print("Thank you for using the Contact Management System. Goodbye!")
            break

        print(message)


def run_demo() -> None:
    """Run the four rubric test cases in order and print their results."""
    contacts: list[dict[str, str]] = []

    def show(title: str, steps: list[str], result: str) -> None:
        print(f"\n--- {title} ---")
        for step in steps:
            print(step)
        print(f"Output: {result}")

    success, message = add_contact(contacts, "Ravi Sharma", "9876543210", "ravi@mail.com")
    show(
        "Test Case 1: Normal Input (Option 1 - Add)",
        ["Name: Ravi Sharma", "Phone: 9876543210", "Email: ravi@mail.com"],
        message,
    )
    assert success

    success, message = add_contact(contacts, "Neha Rao", "9999999999", "")
    show(
        "Test Case 2: Boundary / Minimum Input (10-digit phone, no email)",
        ["Name: Neha Rao", "Phone: 9999999999", "Email: (blank)"],
        message,
    )
    assert success

    success, message = add_contact(contacts, "Amit", "98765", "")
    show(
        "Test Case 3a: Invalid Input (short phone)",
        ["Name: Amit", "Phone: 98765"],
        message,
    )
    assert not success

    success, message = add_contact(contacts, "Amit", "9876543210", "")
    show(
        "Test Case 3b: Invalid Input (duplicate phone)",
        ["Name: Amit", "Phone: 9876543210"],
        message,
    )
    assert not success

    success, message = search_contacts(contacts, "Ravi")
    show("Test Case 4a: Option 3 - Search by name", ["Search: Ravi"], message)
    assert success

    success, message = update_contact(contacts, "Ravi Sharma", "9123456780", "")
    show(
        "Test Case 4b: Option 4 - Update phone",
        ["Name: Ravi Sharma", "New phone: 9123456780"],
        message,
    )
    assert success

    success, message = delete_contact(contacts, "Neha Rao")
    show("Test Case 4c: Option 5 - Delete", ["Name: Neha Rao"], message)
    assert success


if __name__ == "__main__":
    if "--demo" in sys.argv:
        print("CONTACT MANAGEMENT SYSTEM - TEST CASE DEMONSTRATION")
        print("Author: Zaid Shafqut | RUID: RU-26-02560 | PS No: 8")
        run_demo()
    else:
        main()
