# Mini Project: CLI Student Management System

## Features
- Add, view, search, update, and delete students.
- Validate student ID, name, and marks (0-100).
- Save and load records using JSON.
- Handle invalid input and missing/corrupted JSON.
- Write application events and errors to `student_management.log`.
- Provide a menu-driven command-line interface.

## Run
From this folder:

```bash
python main.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Format and lint (Stretch)
Install the tools if permitted:

```bash
python -m pip install black ruff
```

Then run:

```bash
python -m black .
python -m ruff check . --fix
python -m black --check .
python -m ruff check .
```

If your computer's application-control policy blocks package installation, ask your
administrator/IT support to allow the tools or run these commands on an approved
Python environment. The project itself uses only the Python standard library.
