
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent

def clean_data(df):
    """Return a cleaned copy of a student DataFrame."""
    df = df.copy()

    # Remove leading/trailing spaces and standardize text case.
    for col in ["name", "department", "gender"]:
        df[col] = df[col].astype("string").str.strip()

    df["name"] = df["name"].str.title()
    df["department"] = df["department"].str.upper()
    df["department"] = df["department"].replace({
        "COMPUTER SCIENCE": "CSE",
        "MECHANICAL": "MECH"
    })
    df["gender"] = df["gender"].str.upper().replace({
        "FEMALE": "F", "MALE": "M"
    })

    # Convert numeric columns; invalid text becomes NaN.
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df["marks"] = pd.to_numeric(df["marks"], errors="coerce")

    # Replace impossible values with missing values.
    df.loc[~df["age"].between(16, 100), "age"] = pd.NA
    df.loc[~df["marks"].between(0, 100), "marks"] = pd.NA

    # Fill missing numeric values with the column median.
    df["age"] = df["age"].fillna(df["age"].median())
    df["marks"] = df["marks"].fillna(df["marks"].median())

    # Fill missing text values with a clear label.
    df["name"] = df["name"].fillna("Unknown")
    df["department"] = df["department"].fillna("UNKNOWN")
    df["gender"] = df["gender"].fillna("UNKNOWN")

    # Remove duplicate records and keep student IDs unique.
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset="student_id", keep="first")

    df["age"] = df["age"].round().astype(int)
    df["marks"] = df["marks"].round(2)
    return df.reset_index(drop=True)
