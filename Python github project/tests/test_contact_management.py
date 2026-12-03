"""Automated checks for the four rubric test cases and extra edge cases."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from contact_management_system import (  # noqa: E402
    add_contact,
    delete_contact,
    is_valid_phone,
    search_contacts,
    update_contact,
    view_contacts,
)


class RubricTestCases(unittest.TestCase):
    """The four case statements are executed in order on the same contact list."""

    def test_all_four_cases_in_order(self):
        contacts = []

        ok, message = add_contact(contacts, "Ravi Sharma", "9876543210", "ravi@mail.com")
        self.assertTrue(ok)
        self.assertEqual(message, "Contact added: Ravi Sharma | 9876543210")

        ok, message = add_contact(contacts, "Neha Rao", "9999999999")
        self.assertTrue(ok)
        self.assertEqual(message, "Contact added: Neha Rao | 9999999999")

        ok, message = add_contact(contacts, "Amit", "98765")
        self.assertFalse(ok)
        self.assertEqual(message, "Invalid phone number. Enter exactly 10 digits.")

        ok, message = add_contact(contacts, "Amit", "9876543210")
        self.assertFalse(ok)
        self.assertEqual(message, "Contact with this number already exists.")

        ok, message = search_contacts(contacts, "Ravi")
        self.assertTrue(ok)
        self.assertEqual(message, "Ravi Sharma | 9876543210 | ravi@mail.com")

        ok, message = update_contact(contacts, "Ravi Sharma", "9123456780")
        self.assertTrue(ok)
        self.assertEqual(message, "Phone updated: 9123456780")

        ok, message = delete_contact(contacts, "Neha Rao")
        self.assertTrue(ok)
        self.assertEqual(message, "Contact 'Neha Rao' deleted. Total contacts: 1")

        ok, message = search_contacts(contacts, "Ravi Sharma")
        self.assertTrue(ok)
        self.assertEqual(message, "Ravi Sharma | 9123456780 | ravi@mail.com")


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.contacts = []

    def test_phone_validation(self):
        self.assertTrue(is_valid_phone("1234567890"))
        self.assertFalse(is_valid_phone("12345"))
        self.assertFalse(is_valid_phone("12345678901"))
        self.assertFalse(is_valid_phone("abcdefghij"))

    def test_empty_email_is_allowed(self):
        ok, message = add_contact(self.contacts, "Neha Rao", "9999999999", "")
        self.assertTrue(ok)
        self.assertEqual(message, "Contact added: Neha Rao | 9999999999")

    def test_view_empty_and_populated(self):
        ok, message = view_contacts(self.contacts)
        self.assertFalse(ok)
        self.assertEqual(message, "No contacts found.")
        add_contact(self.contacts, "Ravi Sharma", "9876543210", "ravi@mail.com")
        ok, message = view_contacts(self.contacts)
        self.assertTrue(ok)
        self.assertIn("Ravi Sharma", message)

    def test_search_is_case_insensitive(self):
        add_contact(self.contacts, "Ravi Sharma", "9876543210", "ravi@mail.com")
        ok, message = search_contacts(self.contacts, "ravi")
        self.assertTrue(ok)
        self.assertEqual(message, "Ravi Sharma | 9876543210 | ravi@mail.com")

    def test_search_missing_contact(self):
        ok, message = search_contacts(self.contacts, "Nobody")
        self.assertFalse(ok)
        self.assertEqual(message, "No contact found for 'Nobody'.")

    def test_update_rejects_duplicate_phone_and_invalid_phone(self):
        add_contact(self.contacts, "Ravi Sharma", "9876543210", "ravi@mail.com")
        add_contact(self.contacts, "Neha Rao", "9999999999")
        ok, message = update_contact(self.contacts, "Ravi Sharma", "9999999999")
        self.assertFalse(ok)
        self.assertEqual(message, "Contact with this number already exists.")
        ok, message = update_contact(self.contacts, "Ravi Sharma", "123")
        self.assertFalse(ok)
        self.assertEqual(message, "Invalid phone number. Enter exactly 10 digits.")

    def test_delete_missing_contact(self):
        ok, message = delete_contact(self.contacts, "Neha Rao")
        self.assertFalse(ok)
        self.assertEqual(message, "Contact 'Neha Rao' not found.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
