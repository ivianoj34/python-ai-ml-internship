# Student Dataset - Data Dictionary

| Column | Meaning | Data type |
|---|---|---|
| student_id | Unique ID assigned to each student | Integer |
| name | Student name, trimmed and title-cased | Text |
| age | Student age in years | Integer |
| gender | Standardized gender code (F or M) | Text |
| department | Standardized department code (CSE, ECE, MECH) | Text |
| marks | Student marks, from 0 to 100 | Number |

## Cleaning notes
- Removed duplicate rows and duplicate student IDs.
- Removed extra spaces and standardized text case.
- Converted age and marks to numeric values.
- Treated invalid ages and marks as missing values.
- Filled missing numeric values with the median.
- Standardized department and gender labels.
