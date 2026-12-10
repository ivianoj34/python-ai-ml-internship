
import pandas as pd
from data_utils import DATA_DIR, clean_data

def main():
    df = clean_data(pd.read_csv(DATA_DIR / "messy_students.csv"))
    summary = df.groupby("department")["marks"].agg(
        average_marks="mean",
        highest_marks="max"
    ).round(2)
    top = df.loc[df.groupby("department")["marks"].idxmax(),
                 ["department", "name", "marks"]]
    print("Average and highest marks by department:")
    print(summary)
    print("\nTop scorer in each department:")
    print(top.sort_values("department").to_string(index=False))

if __name__ == "__main__":
    main()
