# Contact Management System

**Project Specification No. 8 — Programming Fundamentals and Logic Building Using Python**

Rungta International Skills University  
School of Computer Science and Engineering  
Bachelor of Technology Computer Science and Engineering in association with IBM  
B.Tech / AIML (IBM) / First Semester / Section – A

| Field | Detail |
|---|---|
| Student name | Zaid Shafqut |
| RUID / ERP | RU-26-02560 |
| Project | PS No. 8 — Contact Management System |
| Course code | RU-100-01-0021 |
| Date of allocation | 13 October 2026 |
| Date of submission | 16 November 2026 |
| Language | Python 3 (standard library only) |

---

## 1. Abstract

The Contact Management System is a console application that maintains a personal
contact book. It allows a user to add, view, search, update and delete contacts.
Each contact is represented as a dictionary with the keys `name`, `phone` and
`email`, and all contacts are held in a single list for the lifetime of the program.
A phone number must be exactly ten digits and must not already belong to another
contact. A loop-driven menu provides a simple interface, and every operation
reports a clear success or failure message. The application was verified against
the four case statements supplied with the project specification; all four pass.

## 2. Problem statement

Create a contact book application that supports Create, Read, Update and Delete
(CRUD) operations on contacts with search by name. Phone numbers must be exactly
10 digits and unique. The solution must be written in Python 3 as a single `.py`
file, run from the console, store contacts as a list of dictionaries, provide one
function for each CRUD operation, validate phone numbers, prevent duplicates, and
offer a loop-driven menu with an Exit option.

## 3. Objectives

1. To implement a menu-driven console application using Python 3.
2. To model contacts with lists and dictionaries.
3. To separate each CRUD operation into its own function.
4. To validate input — exactly 10 digits for a phone number, and uniqueness.
5. To search for contacts by full or partial name without case sensitivity.
6. To pass all four prescribed test cases and document the results.

## 4. Requirements

### 4.1 Functional requirements

- The user can add a contact containing a name, phone number and optional email.
- The user can view all contacts in a formatted table.
- The user can search contacts by name.
- The user can update the phone number and/or email of an existing contact.
- The user can delete a contact and see the number of contacts remaining.
- The user can exit the application cleanly from the menu.
- Invalid phone numbers and duplicate phone numbers are rejected with a message.

### 4.2 Bare minimum requirements (from the specification)

| # | Requirement | Implemented |
|---|---|---|
| 1 | Solution in Python 3, one `.py` file, run from console | Yes |
| 2 | Contacts stored as a list of dictionaries (name, phone, email) | Yes |
| 3 | One function for each CRUD operation | Yes |
| 4 | Phone validation and duplicate prevention | Yes |
| 5 | Loop-driven menu with an Exit option | Yes |

## 5. Concepts used

Lists, dictionaries, functions, parameters and return values, `while` loops,
`if`/`elif`/`else`, list comprehensions, string methods (`strip`, `lower`,
`isdigit`), formatted strings (f-strings), tuple returns, and `unittest` for
verification.

## 6. System design

### 6.1 Data structure

```python
contacts = [
    {"name": "Ravi Sharma", "phone": "9876543210", "email": "ravi@mail.com"},
    {"name": "Neha Rao",    "phone": "9999999999", "email": ""},
]
```

The list is created when the program starts and is shared by all menu actions,
so the test cases run in order on the same contact list, as required.

### 6.2 Functions

| Function | Purpose |
|---|---|
| `is_valid_phone(phone)` | Returns `True` only for a string of exactly 10 digits |
| `find_matches(contacts, name)` | Exact-name match first, then partial case-insensitive match |
| `phone_exists(contacts, phone, exclude)` | Detects duplicates; can exclude the record being updated |
| `format_contact(contact)` | Formats one contact as `name \| phone \| email` |
| `add_contact(contacts, name, phone, email)` | **Create** — validates and appends a contact |
| `view_contacts(contacts)` | **Read** — returns all contacts as a table |
| `search_contacts(contacts, query)` | **Read** — returns contacts matching a name |
| `update_contact(contacts, name, new_phone, new_email)` | **Update** — modifies phone/email |
| `delete_contact(contacts, name)` | **Delete** — removes a contact |
| `print_menu()` / `read_choice()` | Displays the menu and validates the menu choice |
| `main()` / `run_demo()` | Interactive loop / automated demonstration |

Each CRUD function returns a `(success, message)` tuple. Keeping the business
logic separate from input and output makes the functions easy to test and keeps
the messages consistent.

### 6.3 Flow of control

1. `main()` creates an empty `contacts` list.
2. `print_menu()` displays six options and `read_choice()` accepts a number 1–6.
3. The selected function is called; success and error messages are printed.
4. Steps 2–3 repeat until the user chooses 6 (Exit).

## 7. Implementation details

- **Phone validation:** `len(phone) == 10 and phone.isdigit()` after stripping
  surrounding whitespace. This rejects short numbers (e.g. `98765`), long numbers
  and non-numeric strings.
- **Duplicate prevention:** `phone_exists()` scans the list using `any()`. During
  an update the current contact is excluded by identity so keeping its own number
  is not treated as a duplicate.
- **Name search:** an exact case-insensitive match is tried first; if none exists,
  a partial substring match is used. This allows `Ravi` to find `Ravi Sharma`.
- **Update:** blank fields leave the existing value unchanged. A phone update is
  validated with the same rules as an add.
- **Delete:** after removal, the message includes `len(contacts)` so the remaining
  total is always accurate.
- **Demo mode:** running with `--demo` executes the four supplied test cases in
  order and asserts that the expected result is obtained; this doubles as a
  viva demonstration.

## 8. Testing

Automated tests live in `tests/test_contact_management.py`. Run them with:

```powershell
python -m unittest discover -s tests -v
```

Result: **8 tests, OK** — one test reproducing all four rubric cases in order and
seven additional validation/edge-case tests.

### 8.1 Rubric test case results

| Case | Input | Expected output | Actual output | Result |
|---|---|---|---|---|
| 1 – Normal | Option 1: add `Ravi Sharma`, `9876543210`, `ravi@mail.com` | `Contact added: Ravi Sharma \| 9876543210` | identical | Pass |
| 2 – Boundary | Add `Neha Rao`, `9999999999` (exactly 10 digits) | `Contact added: Neha Rao \| 9999999999` | identical | Pass |
| 3a – Invalid | Add `Amit`, `98765` | `Invalid phone number. Enter exactly 10 digits.` | identical | Pass |
| 3b – Invalid | Add `Amit`, `9876543210` | `Contact with this number already exists.` | identical | Pass |
| 4a – Search | Option 3: `Ravi` | `Ravi Sharma \| 9876543210 \| ravi@mail.com` | identical | Pass |
| 4b – Update | Option 4: `Ravi Sharma`, new phone `9123456780` | `Phone updated: 9123456780` | identical | Pass |
| 4c – Delete | Option 5: `Neha Rao` | `Contact 'Neha Rao' deleted. Total contacts: 1` | identical | Pass |

The full captured transcript is saved in `tests/sample_output.txt` and can be
regenerated with `python tests/generate_sample_output.py`.

### 8.2 Additional tests

- Ten-digit phone accepted; shorter, longer and alphabetic phones rejected.
- Empty email is accepted (boundary case 2 has no email).
- Viewing an empty list prints `No contacts found.`
- Search is case-insensitive and reports missing contacts clearly.
- Update rejects an invalid phone and a phone belonging to another contact.
- Deleting an unknown name prints a not-found message.

## 9. Sample output

```text
CONTACT MANAGEMENT SYSTEM - TEST CASE DEMONSTRATION
Author: Zaid Shafqut | RUID: RU-26-02560 | PS No: 8

--- Test Case 1: Normal Input (Option 1 - Add) ---
Name: Ravi Sharma
Phone: 9876543210
Email: ravi@mail.com
Output: Contact added: Ravi Sharma | 9876543210

--- Test Case 2: Boundary / Minimum Input (10-digit phone, no email) ---
Name: Neha Rao
Phone: 9999999999
Email: (blank)
Output: Contact added: Neha Rao | 9999999999

--- Test Case 3a: Invalid Input (short phone) ---
Name: Amit
Phone: 98765
Output: Invalid phone number. Enter exactly 10 digits.

--- Test Case 3b: Invalid Input (duplicate phone) ---
Name: Amit
Phone: 9876543210
Output: Contact with this number already exists.

--- Test Case 4a: Option 3 - Search by name ---
Search: Ravi
Output: Ravi Sharma | 9876543210 | ravi@mail.com

--- Test Case 4b: Option 4 - Update phone ---
Name: Ravi Sharma
New phone: 9123456780
Output: Phone updated: 9123456780

--- Test Case 4c: Option 5 - Delete ---
Name: Neha Rao
Output: Contact 'Neha Rao' deleted. Total contacts: 1
```

## 10. Conclusion

The Contact Management System fulfils all requirements of PS No. 8. It implements
complete CRUD behaviour with search, validates phone numbers, prevents duplicate
numbers and provides a friendly menu-driven interface. All four prescribed test
cases and seven extra tests pass, confirming correctness and robustness. The
separation of logic into small functions also satisfies the code-quality and
logic-building criteria of the rubric.

## 11. References

1. *Python Project Description List with Rubrics – 1A*, Rungta International Skills University, 2026 — PS No. 8, Contact Management System.
2. *Python Project Allocation – 1A*, Rungta International Skills University, 2026 — allocation of PS No. 8 to RU-26-02560.
3. Python Software Foundation, *Python 3 documentation* — <https://docs.python.org/3/>.

## Appendix A — Source code (`contact_management_system.py`)

```python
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
```
