# Contact Management System

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)

A menu-driven contact book built with Python. Add, view, search, update, and delete contacts from the terminal. Phone numbers are validated as unique 10-digit values.

## Features

- Add contacts with a name, phone number, and optional email
- View and search contacts by full or partial name
- Update contact details and delete contacts
- Reject invalid or duplicate phone numbers
- Run a built-in demonstration of the project cases
- Run automated checks with Python's `unittest` library

## Run the project

From the project folder:

```bash
python contact_management_system.py
```

Run the demonstration:

```bash
python contact_management_system.py --demo
```

Run the automated checks:

```bash
python -m unittest discover -s tests -v
```

The application and tests use only the Python 3 standard library. Optional report-generation scripts in `docs/` require `python-docx`, `markdown`, and `pymupdf`.

## Project structure

```
python-project/
├── README.md
└── Python github project/
    ├── contact_management_system.py
    ├── Contact Management System Revised.pptx
    ├── docs/
    │   ├── Project_Report.md
    │   ├── Project_Report.docx
    │   ├── Project_Report.pdf
    │   └── report-generation scripts
    ├── tests/
    │   ├── test_contact_management.py
    │   ├── generate_sample_output.py
    │   └── sample_output.txt
    └── .gitignore
```

## Sample output

```text
Contact added: Ravi Sharma | 9876543210
Invalid phone number. Enter exactly 10 digits.
Contact with this number already exists.
Phone updated: 9123456780
Contact 'Neha Rao' deleted. Total contacts: 1
```

## Project materials

- [Detailed project guide](Python%20github%20project/README.md)
- [Source code](Python%20github%20project/contact_management_system.py)
- [Project report (PDF)](Python%20github%20project/docs/Project_Report.pdf)
- [Presentation](Python%20github%20project/Contact%20Management%20System%20Revised.pptx)

## Built with

Python 3
