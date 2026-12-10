
import pandas as pd
from data_utils import DATA_DIR, clean_data

def main():
    df = clean_data(pd.read_csv(DATA_DIR / "messy_students.csv"))
    pivot = pd.pivot_table(
        df, values="marks", index="department", columns="gender",
        aggfunc="mean", fill_value=0
    ).round(2)
    print("Mean marks by department and gender:")
    print(pivot)

if __name__ == "__main__":
    main()
