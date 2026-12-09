#!/usr/bin/env python3
"""
Contact Book
============

A command-line application for storing and managing contacts.

Features
--------
* Add, view, search, edit and delete contacts.
* Each contact stores a name, phone number, email and address.
* Contacts are saved to a JSON file (contacts.json) next to this script,
  so they are still there the next time the program runs.
* Validation of names, phone numbers and email addresses.
* Duplicate protection: two contacts cannot share the same name.
* Search by any part of the name, phone number or email.
* Contacts are always displayed in alphabetical order.
* Safe file handling: a missing or damaged data file never crashes the
  program.

How to run
----------
    python contact_book.py

Requires only the Python standard library (Python 3.6+).
"""

import json
import os
import re

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# The data file is stored in the same folder as this script, so the
# program works no matter which folder the terminal is in.
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "contacts.json")

# A simple email pattern: something@something.something
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# Phone numbers may contain digits, spaces, dashes, brackets and an
# optional leading plus sign. They need 7 to 15 digits in total.
PHONE_PATTERN = re.compile(r"^\+?[\d\s\-()]+$")


# ---------------------------------------------------------------------------
# Data storage
# ---------------------------------------------------------------------------

def load_contacts():
    """
    Load contacts from the JSON data file.

    If the file does not exist, an empty contact book is returned. If the
    file is damaged or unreadable, a warning is shown and an empty contact
    book is returned instead of crashing.

    Returns:
        dict: Mapping of contact name -> contact details dictionary.
    """
    if not os.path.exists(DATA_FILE):
        return {}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        if isinstance(data, dict):
            return data
        print("Warning: data file has an unexpected format. Starting empty.")
    except (json.JSONDecodeError, OSError):
        print("Warning: could not read the data file. Starting empty.")
    return {}


def save_contacts(contacts):
    """
    Save all contacts to the JSON data file.

    Args:
        contacts (dict): Mapping of contact name -> details dictionary.

    Returns:
        bool: True if saved successfully, False otherwise.
    """
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=4, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"Error: could not save contacts ({error}).")
        return False


# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------

def is_valid_phone(phone):
    """
    Check whether a phone number looks valid.

    Args:
        phone (str): The phone number text.

    Returns:
        bool: True if it uses allowed characters and has 7-15 digits.
    """
    if not PHONE_PATTERN.match(phone):
        return False
    digit_count = sum(ch.isdigit() for ch in phone)
    return 7 <= digit_count <= 15


def is_valid_email(email):
    """
    Check whether an email address looks valid.

    Args:
        email (str): The email text.

    Returns:
        bool: True if it matches a simple name@domain.tld pattern.
    """
    return bool(EMAIL_PATTERN.match(email))


# ---------------------------------------------------------------------------
# Input helpers
# ---------------------------------------------------------------------------

def ask_name(prompt="Name: "):
    """
    Ask for a non-empty name.

    Args:
        prompt (str): The text shown to the user.

    Returns:
        str: The trimmed name.
    """
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Name cannot be empty.")


def ask_phone(current=None):
    """
    Ask for a phone number and validate it.

    When editing, pressing Enter keeps the current value.

    Args:
        current (str, optional): Existing phone number, if editing.

    Returns:
        str: A valid phone number.
    """
    suffix = f" [{current}]" if current else ""
    while True:
        phone = input(f"Phone{suffix}: ").strip()
        if phone == "" and current is not None:
            return current
        if is_valid_phone(phone):
            return phone
        print("Invalid phone number. Use 7-15 digits "
              "(spaces, dashes, brackets and a leading + are allowed).")


def ask_email(current=None):
    """
    Ask for an email address. Leaving it blank is allowed.

    When editing, pressing Enter keeps the current value, and typing a
    single dash (-) clears it.

    Args:
        current (str, optional): Existing email, if editing.

    Returns:
        str: A valid email address, or an empty string.
    """
    suffix = f" [{current}]" if current else ""
    while True:
        email = input(f"Email (optional){suffix}: ").strip()
        if email == "":
            return current if current is not None else ""
        if email == "-":
            return ""
        if is_valid_email(email):
            return email
        print("Invalid email address. Example: name@example.com")


def ask_address(current=None):
    """
    Ask for an address. Leaving it blank is allowed.

    When editing, pressing Enter keeps the current value, and typing a
    single dash (-) clears it.

    Args:
        current (str, optional): Existing address, if editing.

    Returns:
        str: The address text, or an empty string.
    """
    suffix = f" [{current}]" if current else ""
    address = input(f"Address (optional){suffix}: ").strip()
    if address == "":
        return current if current is not None else ""
    if address == "-":
        return ""
    return address


def find_name(contacts, name):
    """
    Find a stored contact name ignoring upper/lower case.

    Args:
        contacts (dict): The contact book.
        name (str): The name to look for.

    Returns:
        str or None: The stored spelling of the name, or None if absent.
    """
    for stored in contacts:
        if stored.lower() == name.lower():
            return stored
    return None


def confirm(question):
    """
    Ask a yes/no question.

    Args:
        question (str): The question to display.

    Returns:
        bool: True for yes, False for no.
    """
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer 'y' or 'n'.")


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

def print_contact(name, details):
    """
    Print a single contact in a readable block.

    Args:
        name (str): The contact's name.
        details (dict): Dictionary with phone, email and address keys.
    """
    print(f"  Name    : {name}")
    print(f"  Phone   : {details.get('phone', '')}")
    print(f"  Email   : {details.get('email') or '-'}")
    print(f"  Address : {details.get('address') or '-'}")


def print_contact_list(contacts, names):
    """
    Print several contacts in alphabetical order.

    Args:
        contacts (dict): The contact book.
        names (list[str]): Names of the contacts to display.
    """
    for number, name in enumerate(sorted(names, key=str.lower), start=1):
        print(f"\n{number}.")
        print_contact(name, contacts[name])


# ---------------------------------------------------------------------------
# Menu actions
# ---------------------------------------------------------------------------

def add_contact(contacts):
    """
    Add a new contact after validating the details.

    Args:
        contacts (dict): The contact book (modified in place).
    """
    print("\n--- Add contact ---")
    name = ask_name()

    if find_name(contacts, name):
        print(f"A contact named '{name}' already exists. "
              "Use Edit to change it.")
        return

    phone = ask_phone()
    email = ask_email()
    address = ask_address()

    contacts[name] = {"phone": phone, "email": email, "address": address}
    if save_contacts(contacts):
        print(f"Contact '{name}' added.")


def view_contacts(contacts):
    """
    Display all contacts in alphabetical order.

    Args:
        contacts (dict): The contact book.
    """
    print("\n--- All contacts ---")
    if not contacts:
        print("Your contact book is empty.")
        return

    print_contact_list(contacts, list(contacts))
    print(f"\nTotal: {len(contacts)} contact(s).")


def search_contacts(contacts):
    """
    Search contacts by part of the name, phone number or email.

    The search ignores upper/lower case.

    Args:
        contacts (dict): The contact book.
    """
    print("\n--- Search contacts ---")
    term = input("Search for: ").strip().lower()
    if not term:
        print("Nothing to search for.")
        return

    matches = [
        name for name, details in contacts.items()
        if term in name.lower()
        or term in details.get("phone", "").lower()
        or term in details.get("email", "").lower()
    ]

    if not matches:
        print("No matching contacts found.")
        return

    print_contact_list(contacts, matches)
    print(f"\n{len(matches)} match(es) found.")


def edit_contact(contacts):
    """
    Edit an existing contact.

    Pressing Enter at a prompt keeps the current value. The contact can
    also be renamed, as long as the new name is not already taken.

    Args:
        contacts (dict): The contact book (modified in place).
    """
    print("\n--- Edit contact ---")
    name = find_name(contacts, ask_name("Name of the contact to edit: "))
    if name is None:
        print("Contact not found.")
        return

    details = contacts[name]
    print("\nCurrent details:")
    print_contact(name, details)
    print("\nPress Enter to keep a value. Type - to clear email/address.\n")

    new_name = input(f"Name [{name}]: ").strip() or name
    existing = find_name(contacts, new_name)
    if existing and existing != name:
        print(f"A contact named '{new_name}' already exists. "
              "Edit cancelled.")
        return

    phone = ask_phone(details.get("phone"))
    email = ask_email(details.get("email", ""))
    address = ask_address(details.get("address", ""))

    # Remove the old entry first so renaming does not leave a duplicate.
    del contacts[name]
    contacts[new_name] = {"phone": phone, "email": email, "address": address}

    if save_contacts(contacts):
        print(f"Contact '{new_name}' updated.")


def delete_contact(contacts):
    """
    Delete a contact after asking for confirmation.

    Args:
        contacts (dict): The contact book (modified in place).
    """
    print("\n--- Delete contact ---")
    name = find_name(contacts, ask_name("Name of the contact to delete: "))
    if name is None:
        print("Contact not found.")
        return

    print()
    print_contact(name, contacts[name])
    if confirm(f"\nDelete '{name}' permanently?"):
        del contacts[name]
        if save_contacts(contacts):
            print(f"Contact '{name}' deleted.")
    else:
        print("Deletion cancelled.")


# ---------------------------------------------------------------------------
# Main program
# ---------------------------------------------------------------------------

def print_menu():
    """Print the main menu."""
    print("\n" + "=" * 44)
    print("              CONTACT BOOK")
    print("=" * 44)
    print("  1. Add contact")
    print("  2. View all contacts")
    print("  3. Search contacts")
    print("  4. Edit contact")
    print("  5. Delete contact")
    print("  6. Exit")


def main():
    """
    Run the main menu loop.

    Loads the saved contacts, then keeps showing the menu until the user
    chooses to exit. Ctrl+C or end-of-input also exits gracefully.
    """
    contacts = load_contacts()

    # Menu choice -> function that handles it.
    actions = {
        "1": add_contact,
        "2": view_contacts,
        "3": search_contacts,
        "4": edit_contact,
        "5": delete_contact,
    }

    try:
        while True:
            print_menu()
            choice = input("Choose an option (1-6): ").strip()

            if choice == "6":
                break
            action = actions.get(choice)
            if action:
                action(contacts)
            else:
                print("Invalid choice. Please enter a number from 1 to 6.")
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram interrupted.")

    print("\nGoodbye! Your contacts are saved.")


# Only run the program when executed directly, not when imported as a module.
if __name__ == "__main__":
    main()