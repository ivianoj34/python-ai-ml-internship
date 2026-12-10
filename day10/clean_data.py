
from pathlib import Path
import pandas as pd
from data_utils import DATA_DIR, clean_data

def main():
    raw = pd.read_csv(DATA_DIR / "messy_students.csv")
    cleaned = clean_data(raw)
    cleaned.to_csv(DATA_DIR / "cleaned_students.csv", index=False)
    print("Cleaned data (first 10 rows):")
    print(cleaned.head(10).to_string(index=False))
    print(f"\nRows before cleaning: {len(raw)}")
    print(f"Rows after cleaning:  {len(cleaned)}")
    print("\nSaved: cleaned_students.csv")

if __name__ == "__main__":
    main()
