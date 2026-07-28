import pandas as pd


def clean_dataframe(df: pd.DataFrame):
    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing values
    df["department"] = df["department"].fillna("Unknown")
    df["status"] = df["status"].fillna("Active")

    # Salary should be numeric
    df["salary"] = pd.to_numeric(
        df["salary"],
        errors="coerce"
    )

    df["salary"] = df["salary"].fillna(0)

    # Convert hire_date
    df["hire_date"] = pd.to_datetime(
        df["hire_date"],
        errors="coerce"
    )

    # Remove rows with invalid dates
    df = df.dropna(subset=["hire_date"])

    return df