<div align="center">

# 📇 Contact Manager

### A Simple Python CLI Application for Persistent Contact Management

**Create, view, search, update, and delete contacts directly from the terminal.**

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Storage-JSON-F7DF1E?style=for-the-badge&logo=json&logoColor=black" alt="JSON" />
  <img src="https://img.shields.io/badge/Interface-Command%20Line-111827?style=for-the-badge" alt="Command Line" />
  <img src="https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A?style=for-the-badge" alt="No External Dependencies" />
</p>

**Mini research project developed for the Dyizan Academic Internship.**

[Overview](#overview) •
[Features](#features) •
[How It Works](#how-it-works) •
[Installation](#installation) •
[Usage](#usage) •
[Roadmap](#future-enhancements)

</div>

---

## Overview

**Contact Manager** is a menu-driven Python application that allows users to manage contact information from the command line.

Each contact contains:

- A unique numeric ID
- Name
- Phone number
- Email address

The application stores all records inside `contacts.json`, allowing contacts to remain available after the program is closed and restarted.

This project demonstrates fundamental Python concepts such as:

- Functions
- Loops and conditional statements
- Lists and dictionaries
- User input
- File handling
- JSON serialization and deserialization
- Basic exception handling
- CRUD operations

---

## Features

| Feature | Description |
|---|---|
| ➕ Add Contact | Create and save a contact with name, phone number, and email |
| 📋 View Contacts | Display every stored contact in a readable format |
| 🔎 Search Contacts | Search by full or partial name and phone number |
| ✏️ Update Contact | Modify selected fields while preserving unchanged values |
| 🗑️ Delete Contact | Remove a contact using its ID |
| 💾 Persistent Storage | Save records locally in a JSON file |
| 🔢 ID Management | Assign IDs to contacts and reorder them after deletion |
| 🧭 Menu Navigation | Continue using the program until the Exit option is selected |

---

## Application Preview

<p align="center">
  <img src="screenshots/Screenshot%202026-02-02%20230029.png" width="800" alt="Contact Manager terminal output" />
</p>

---

## How It Works

```mermaid
flowchart TD
    A["Start Application"] --> B["Load Main Menu"]
    B --> C{"Select an option"}

    C -->|1| D["Add Contact"]
    C -->|2| E["View Contacts"]
    C -->|3| F["Search Contacts"]
    C -->|4| G["Update Contact"]
    C -->|5| H["Delete Contact"]
    C -->|6| I["Exit"]

    D --> J["Load contacts.json"]
    D --> K["Collect contact details"]
    K --> L["Append new contact"]
    L --> M["Save contacts.json"]

    E --> N["Load and display contacts"]
    F --> O["Match name or phone"]
    G --> P["Find contact by ID"]
    P --> Q["Update non-empty fields"]
    Q --> M
    H --> R["Remove contact by ID"]
    R --> S["Reassign IDs"]
    S --> M

    M --> B
    N --> B
    O --> B
    Q --> B
    S --> B
```

---

## CRUD Operations

The application implements the four fundamental data-management operations:

| CRUD operation | Function | Purpose |
|---|---|---|
| Create | `add_contact()` | Adds a new contact |
| Read | `view_contacts()` and `search_contact()` | Displays or searches stored contacts |
| Update | `update_contact()` | Modifies an existing contact |
| Delete | `delete_contact()` | Removes an existing contact |

---

## Project Structure

```text
python-research-project/
│
├── main.py
├── contacts.json
├── README.md
└── screenshots/
    └── Screenshot 2026-02-02 230029.png
```

### File Responsibilities

| File | Purpose |
|---|---|
| `main.py` | Contains the complete command-line application |
| `contacts.json` | Stores contact records between program sessions |
| `README.md` | Provides project documentation |
| `screenshots/` | Contains a terminal screenshot of the application |

---

## Data Format

Contacts are stored as a JSON array.

```json
[
  {
    "id": 1,
    "name": "Demo User",
    "phone": "9876543210",
    "email": "demo@example.com"
  }
]
```

When `contacts.json` does not exist, the application starts with an empty list and creates the file after the first contact is saved.

---

## Core Functions

### `load_contacts()`

- Checks whether `contacts.json` exists
- Returns an empty list when the file is missing
- Reads and converts JSON records into Python objects

### `save_contacts(contacts)`

- Converts the Python contact list into JSON
- Writes formatted data using an indentation of four spaces

### `add_contact()`

- Collects name, phone number, and email
- Assigns the next available numeric ID
- Appends the new record and saves it

### `view_contacts()`

- Loads all contacts
- Shows a message when the contact list is empty
- Prints every contact in a single-line format

### `search_contact()`

- Accepts a name or phone-number keyword
- Performs a case-insensitive name search
- Supports partial matches
- Displays every matching contact

### `update_contact()`

- Selects a contact by ID
- Allows fields to be changed individually
- Keeps the original value when the user leaves an input blank

### `delete_contact()`

- Removes the selected contact
- Reassigns IDs so that they remain sequential
- Saves the updated contact list

---

## Installation

### Prerequisites

- Python 3.x
- A terminal, command prompt, or integrated terminal

The project uses only Python standard-library modules:

```python
import json
import os
```

No external package installation is required.

### Clone the Repository

```bash
git clone https://github.com/Nithish-code17/python-research-project.git
cd python-research-project
```

---

## Usage

Run the application from the repository directory:

```bash
python main.py
```

On systems where Python 3 uses a separate command:

```bash
python3 main.py
```

The following menu will appear:

```text
========== CONTACT MANAGER APP ==========
1. Add Contact
2. View Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit
```

Enter a number from `1` to `6` and follow the prompts.

---

## Example Operations

### Add a Contact

```text
Enter your choice (1-6): 1
Enter Name: Arun Kumar
Enter Phone Number: 9876543210
Enter Email: arun@example.com
✅ Contact Added Successfully!
```

### Search for a Contact

```text
Enter your choice (1-6): 3
Enter name or phone to search: arun
✅ Found: {'id': 1, 'name': 'Arun Kumar', 'phone': '9876543210', 'email': 'arun@example.com'}
```

### Update a Contact

```text
Enter Contact ID to update: 1
Leave blank to keep old value.
New Name (Arun Kumar):
New Phone (9876543210): 9123456780
New Email (arun@example.com):
✅ Contact Updated Successfully!
```

---

## Privacy Notice

The current repository includes a populated `contacts.json` file containing personal contact information.

Before sharing, cloning for demonstration, or accepting contributions, replace its contents with:

```json
[]
```

or use clearly fictional sample records.

For a public repository, a safer structure is:

```text
contacts.example.json
```

with `contacts.json` excluded through `.gitignore`:

```gitignore
contacts.json
```

---

## Current Limitations

- Names, phone numbers, and email addresses are not validated.
- Duplicate contacts are allowed.
- An invalid JSON file can cause the application to stop.
- Search supports name and phone only, not email.
- Delete confirmation is not requested.
- The delete operation prints a success message even when the selected ID does not exist.
- IDs are based on list length and are reassigned after deletion.
- Data is stored as plain text and is not encrypted.
- The application has no automated tests.
- It supports only one local JSON data file.
- There is no graphical user interface.

---

## Future Enhancements

- [ ] Validate phone numbers and email addresses
- [ ] Prevent duplicate contacts
- [ ] Search by email and ID
- [ ] Add confirmation before deletion
- [ ] Report when a delete ID does not exist
- [ ] Handle malformed JSON safely
- [ ] Use UUIDs or stable IDs
- [ ] Sort contacts alphabetically
- [ ] Export contacts to CSV
- [ ] Import contacts from CSV
- [ ] Add automated tests
- [ ] Add password protection
- [ ] Build a Tkinter desktop interface
- [ ] Replace JSON storage with SQLite
- [ ] Package the project as an installable Python application

---

## Learning Outcomes

This project provides practical experience with:

- Structuring a Python program with reusable functions
- Building a continuous menu loop
- Representing records using dictionaries
- Managing multiple records using lists
- Reading and writing JSON files
- Implementing CRUD operations
- Handling basic user-input errors
- Preserving application data between sessions

---

## Author

<div align="center">

### Nithish Sarwin

Artificial Intelligence & Machine Learning Student  
Java, Python and Backend Developer

[GitHub](https://github.com/Nithish-code17) ·
[LinkedIn](https://linkedin.com/in/nithishsarwin) ·
[Email](mailto:mnithishsarwin@gmail.com)

</div>

---

<div align="center">

**A beginner-friendly Python project demonstrating persistent CRUD operations with JSON.**

⭐ Star the repository if this project helped you learn Python file handling.

</div>
