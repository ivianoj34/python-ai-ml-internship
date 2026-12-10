
import pandas as pd
from data_utils import DATA_DIR, clean_data

def main():
    df = clean_data(pd.read_csv(DATA_DIR / "messy_students.csv"))
    q1 = df["marks"].quantile(0.25)
    q3 = df["marks"].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    filtered = df[df["marks"].between(lower, upper)].copy()
    print(f"IQR lower bound: {lower:.2f}")
    print(f"IQR upper bound: {upper:.2f}")
    print(f"Outliers removed: {len(df) - len(filtered)}")
    print("\nStatistics BEFORE removing outliers:")
    print(df["marks"].describe().round(2))
    print("\nStatistics AFTER removing outliers:")
    print(filtered["marks"].describe().round(2))
    filtered.to_csv(DATA_DIR / "students_without_outliers.csv", index=False)
    print("\nSaved: students_without_outliers.csv")

if __name__ == "__main__":
    main()
