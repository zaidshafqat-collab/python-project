# Contact Management System (PS No. 8)

**Course:**Programming Fundamentals and Logic Building Using Python (RU-100-01-0021)  
**Programme:**B.Tech / AIML (IBM) / First Semester / Section – A  
**Student:**Zaid Shafqut — RU-26-02560  
**University:**Rungta International Skills University, School of Computer Science and Engineering  
**Date of allocation:**13 October 2026 | **Date of submission:**16 November 2026

---

## Overview

A menu-driven console application that maintains a contact book. Contacts are stored
as dictionaries inside a list, and the program supports **C**reate, **R**ead,
**U**pdate and **D**elete operations plus name-based search. Every phone number must
be exactly 10 digits and unique.

No third-party packages are required — the project uses only the Python 3 standard
library.

## Features

| Option | Operation | Description |
|---|---|---|
| 1 | Add Contact | Validates 10-digit phone and rejects duplicates |
| 2 | View All Contacts | Displays every saved contact in a table |
| 3 | Search Contact | Finds a contact by full or partial name (case-insensitive) |
| 4 | Update Contact | Changes the phone and/or email of an existing contact |
| 5 | Delete Contact | Removes a contact and shows the remaining count |
| 6 | Exit | Closes the application |

**Concepts used:** lists, dictionaries, functions, loops, conditions, string methods,
validation, CRUD operations.

## Project structure

```
.
├── contact_management_system.py      # main program (single .py file as required)
├── tests/
│   ├── test_contact_management.py    # unittest suite for the 4 rubric cases + edge cases
│   ├── generate_sample_output.py     # regenerates the proof transcript
│   └── sample_output.txt             # captured output of the 4 rubric test cases
├── docs/
│   ├── Project_Report.md             # documentation / report (Markdown)
│   ├── Project_Report.docx           # documentation / report (Word)
│   ├── Project_Report.pdf            # documentation / report (PDF)
│   ├── generate_report_docx.py       # regenerates the Word report from Markdown
│   └── generate_report_pdf.py        # regenerates the PDF report from Markdown
└── README.md
```

## How to run

```powershell
# Interactive application
python contact_management_system.py

# Built-in demonstration of all four rubric test cases
python contact_management_system.py --demo

# Automated verification (8 tests)
python -m unittest discover -s tests -v

# Regenerate the output proof file
python tests/generate_sample_output.py
```

The application and tests need no external packages. The report generators are
development-only tools; install `python-docx`, `markdown` and `pymupdf` if you want
to rebuild the Word/PDF versions:

```powershell
python docs/generate_report_docx.py
python docs/generate_report_pdf.py
```

## Rubric test cases

Test cases are executed in order on the same contact list.

| Case | Input | Expected output | Status |
|---|---|---|---|
| 1 – Normal | Add `Ravi Sharma`, `9876543210`, `ravi@mail.com` | `Contact added: Ravi Sharma \| 9876543210` | Pass |
| 2 – Boundary | Add `Neha Rao`, `9999999999` | `Contact added: Neha Rao \| 9999999999` | Pass |
| 3 – Invalid | Add `Amit`, `98765`; then `Amit`, `9876543210` | `Invalid phone number. Enter exactly 10 digits.` / `Contact with this number already exists.` | Pass |
| 4 – Different valid | Search `Ravi`; update phone of `Ravi Sharma` to `9123456780`; delete `Neha Rao` | `Ravi Sharma \| 9876543210 \| ravi@mail.com` / `Phone updated: 9123456780` / `Contact 'Neha Rao' deleted. Total contacts: 1` | Pass |

The complete captured transcript is in [`tests/sample_output.txt`](tests/sample_output.txt).

## Uploading to GitHub

Git is not installed on the current machine; install it from <https://git-scm.com/downloads>
then run the following from this folder:

```powershell
git init
git add .
git commit -m "Add Contact Management System project (PS 8)"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repository>.git
git push -u origin main
```

Upload this `README.md`, the source file, the `tests/` folder and the `docs/` folder.

