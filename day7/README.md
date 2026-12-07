# Python Internship Tasks – Set 2

Each task is provided as a separate Python file. The mini project for Task 5 is
inside `mini_student_management/`.

## Task files
1. `task1_timer_decorator.py` – timer decorator applied to two functions.
2. `task2_matching_lines.py` – generator reads a file line by line and yields matches.
3. `task3_extract_with_regex.py` – extracts emails, phone numbers, and dates.
4. `task4_public_api.py` – calls Open-Meteo and GitHub public APIs without API keys.
5. `mini_student_management/` – CLI Student Management mini project.
6. `mini_student_management/tests/test_manager.py` – five unit tests.
7. Git workflow – see below.
8. Stretch – Black and Ruff configuration is in `mini_student_management/pyproject.toml`.

## Run individual tasks
Run these commands from this folder:

```bash
python task1_timer_decorator.py
python task2_matching_lines.py
python task3_extract_with_regex.py
python task4_public_api.py
```

For Task 2, use `sample_large_text.txt` as the input filename.

## Run the mini project
```bash
cd mini_student_management
python main.py
```

Run tests:
```bash
python -m unittest discover -s tests -v
```

The mini project uses only Python's standard library.

## Task 7 – Git feature branch and pull request
Run these commands from the repository root after placing the task files in it:

```bash
git status
git switch -c feature/student-management
git add .
git commit -m "Add Python internship tasks and student management project"
git push -u origin feature/student-management
```

Then open your repository on GitHub:
1. Select **Compare & pull request** for `feature/student-management`.
2. Review the changed files and create the pull request.
3. After checks/review, click **Merge pull request**, then confirm.
4. Optionally delete the feature branch on GitHub after merging.

If `git switch` is not supported by your Git version, use:
`git checkout -b feature/student-management`.

## Stretch – Black and Ruff
Install tools in your active virtual environment if permitted:

```bash
python -m pip install black ruff
```

From `mini_student_management/` run:

```bash
python -m black .
python -m ruff check . --fix
python -m black --check .
python -m ruff check .
```

Do not commit virtual environments, log files, or personal secrets.
