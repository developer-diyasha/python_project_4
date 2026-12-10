# Contact Book

A command-line application written in Python for storing and managing contacts. Contacts are saved to a JSON file, so they are still there the next time you run the program.

## Features

- Add, view, search, edit and delete contacts
- Each contact stores a name, phone number, email and address
- Contacts are saved automatically to `contacts.json`
- Validation of phone numbers (7-15 digits) and email addresses
- Duplicate protection: two contacts cannot share the same name (upper/lower case is ignored)
- Search by any part of the name, phone number or email
- Contacts are always shown in alphabetical order
- Confirmation before deleting a contact
- Safe file handling: a missing or damaged data file does not crash the program

<img width="671" height="777" alt="image" src="https://github.com/user-attachments/assets/f59b7e52-801d-4a1d-978e-73ce3a9feb76" />

## Requirements

- Python 3.6 or newer
- No third-party packages (standard library only)

## How to Run

```bash
python contact_book.py
```

On some systems you may need to use `python3` instead of `python`.

Run the command from the folder that contains `contact_book.py`. In VS Code, use **File → Open Folder** to open that folder, then open the terminal from **Terminal → New Terminal**.

## How to Use

When the program starts, a menu is shown:

| Option | Action                                                         |
|--------|----------------------------------------------------------------|
| 1      | Add a new contact                                              |
| 2      | View all contacts                                              |
| 3      | Search contacts by name, phone or email                        |
| 4      | Edit an existing contact                                       |
| 5      | Delete a contact (asks for confirmation)                       |
| 6      | Exit                                                           |

### Adding a contact

Enter the name and phone number. Email and address are optional, so you can press Enter to skip them.

### Editing a contact

Press Enter at any prompt to keep the current value. For email and address, type `-` to clear the value. You can also rename a contact as long as the new name is not already used.

### Searching

Type any part of a name, phone number or email. The search ignores upper and lower case.

## Example Session

```
============================================
              CONTACT BOOK
============================================
  1. Add contact
  2. View all contacts
  3. Search contacts
  4. Edit contact
  5. Delete contact
  6. Exit
Choose an option (1-6): 1

--- Add contact ---
Name: Asha Rao
Phone: +91 98765 43210
Email (optional): asha@example.com
Address (optional): Indore
Contact 'Asha Rao' added.
```

## Data Storage

Contacts are stored in `contacts.json`, which is created in the same folder as `contact_book.py` the first time you add a contact. The file is plain JSON and looks like this:

```json
{
    "Asha Rao": {
        "phone": "+91 98765 43210",
        "email": "asha@example.com",
        "address": "Indore"
    }
}
```

To start with an empty contact book, delete `contacts.json`. To move your contacts to another computer, copy the file along with the program.

## Project Structure

```
.
├── contact_book.py   # Program source code
├── contacts.json     # Created automatically when you add contacts
└── README.md         # Project documentation
```

## Code Overview

| Function                | Purpose                                                    |
|-------------------------|------------------------------------------------------------|
| `load_contacts()`       | Reads contacts from the JSON file                          |
| `save_contacts()`       | Writes contacts to the JSON file                           |
| `is_valid_phone()`      | Checks a phone number                                      |
| `is_valid_email()`      | Checks an email address                                    |
| `ask_name()`            | Asks for a non-empty name                                  |
| `ask_phone()`           | Asks for a valid phone number                              |
| `ask_email()`           | Asks for an optional, valid email                          |
| `ask_address()`         | Asks for an optional address                               |
| `find_name()`           | Finds a stored name ignoring upper/lower case              |
| `confirm()`             | Asks a yes/no question                                     |
| `print_contact()`       | Prints one contact                                         |
| `print_contact_list()`  | Prints several contacts alphabetically                     |
| `add_contact()`         | Adds a new contact                                         |
| `view_contacts()`       | Shows all contacts                                         |
| `search_contacts()`     | Searches contacts                                          |
| `edit_contact()`        | Edits or renames a contact                                 |
| `delete_contact()`      | Deletes a contact after confirmation                       |
| `main()`                | Runs the menu loop                                         |

## Customization

- **Change the data file location:** edit `DATA_FILE` at the top of `contact_book.py`.
- **Change the phone rules:** edit `PHONE_PATTERN` and the digit limits in `is_valid_phone()`.
- **Change the email rule:** edit `EMAIL_PATTERN`.
- **Add a new field, such as birthday:** add it where contacts are created in `add_contact()` and `edit_contact()`, and show it in `print_contact()`.

## Privacy Note

Contacts are stored as plain text in `contacts.json` on your computer. Nothing is sent over the internet. Avoid sharing that file, and do not upload it to a public repository such as GitHub. Add `contacts.json` to a `.gitignore` file if you use Git.
