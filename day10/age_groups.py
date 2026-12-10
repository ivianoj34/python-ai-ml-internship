
import pandas as pd
from data_utils import DATA_DIR, clean_data

def main():
    df = clean_data(pd.read_csv(DATA_DIR / "messy_students.csv"))
    bins = [0, 18, 20, 22, 100]
    labels = ["18 or below", "19-20", "21-22", "Above 22"]
    df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels,
                             include_lowest=True)
    counts = df["age_group"].value_counts(sort=False)
    print(df[["name", "age", "age_group"]].to_string(index=False))
    print("\nStudent count in each age group:")
    print(counts)

if __name__ == "__main__":
    main()
