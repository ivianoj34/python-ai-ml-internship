# Student Data Cleaning and Analysis Tasks

This folder contains a separate Python program for each task.

## Files
- `messy_students.csv` - deliberately messy input dataset used by Tasks 1, 2, 3, 5, 6 and 7.
- `students.csv`, `marks.csv` - input tables used by Task 4.
- `data_utils.py` - reusable `clean_data(df)` function (Stretch task).
- `task1_clean_data.py` ... `task7_save_clean_csv.py` - one program per task.

## Setup
Install the required libraries:

```bash
python -m pip install pandas
```

## Run
Open a terminal in this folder and run one task at a time:

```bash
python task1_clean_data.py
python task2_groupby_department.py
python task3_pivot_table.py
python task4_merge_tables.py
python task5_age_groups.py
python task6_iqr_outliers.py
python task7_save_clean_csv.py
```

Run `task1_clean_data.py` to create `cleaned_students.csv`.
Task 6 creates `students_without_outliers.csv`.
Task 7 creates `clean.csv` and `data_dictionary.md`.

All paths are handled relative to this folder, so you can run the scripts from this directory.
