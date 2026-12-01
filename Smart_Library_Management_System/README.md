# Smart Library Management System

Unit 1 project for Python Programming (Computational Thinking and Basic Program Development).

A console-based, menu-driven prototype that lets a college librarian add books, list all books,
search by Book ID or title, issue books and accept returns, while keeping available copy counts accurate.

## Requirements

- Python 3.8 or later
- No third-party packages

## How to run

```bash
python library_system.py
```

Then choose an option from the menu:

| Option | Action |
|---|---|
| 1 | Add a new book (unique ID, title, author, number of copies) |
| 2 | Display all books in a formatted table |
| 3 | Search by Book ID (exact) or Title (partial, case-insensitive) |
| 4 | Issue a book (only if a copy is available) |
| 5 | Return a book (only if a copy is currently issued) |
| 6 | Exit |

## How to test

```bash
python -m unittest discover -s tests -v
```

The test suite covers all 12 test cases in the Testing & Debugging Report plus extra edge cases
(empty input, zero/negative copies, unknown IDs, empty library).

## Project structure

```
Smart_Library_Management_System/
├── library_system.py          # Main Python source file
├── docs/
│   ├── Smart_Library_Project_Document.docx   # Complete implementation document
│   ├── problem_statement.docx
│   ├── requirements.docx
│   ├── algorithms.docx
│   ├── flowcharts/            # PNG flowchart for every function + main menu
│   └── pseudocode.docx
├── tests/
│   ├── test_cases.docx        # Testing & debugging report
│   └── test_library_system.py # Automated unittest suite
├── .gitignore
└── README.md
```

## Limitations (Unit 1 scope)

Data is held in memory only and is lost when the program exits. Saving to a file and tracking
which student borrowed which book are planned for later units.
