
import pandas as pd
from data_utils import DATA_DIR

def main():
    students = pd.read_csv(DATA_DIR / "students.csv")
    marks = pd.read_csv(DATA_DIR / "marks.csv")
    merged = students.merge(marks, on="student_id", how="left")
    print("Merged table (left join):")
    print(merged.to_string(index=False))
    print("\nExplanation:")
    print("- A left join keeps every row from the students table.")
    print("- Matching marks are added using student_id.")
    print("- A student without a matching marks row gets NaN in marks.")
    print("- A marks-only ID (such as 99) is not included.")

if __name__ == "__main__":
    main()
