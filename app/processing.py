import pandas as pd


REQUIRED_COLUMNS = [
    "employee_id",
    "name",
    "department",
    "salary",
    "hire_date",
    "status",
    "email"
]


def clean_employee_data(df: pd.DataFrame):

    # Check required columns
    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )


    # Remove duplicate rows
    df = df.drop_duplicates()


    # Handle missing values

    df["name"] = (
        df["name"]
        .fillna("Unknown")
    )


    df["department"] = (
        df["department"]
        .fillna("Unknown")
    )


    df["status"] = (
        df["status"]
        .fillna("inactive")
    )


    # Convert salary to numeric

    df["salary"] = pd.to_numeric(
        df["salary"],
        errors="coerce"
    )


    # Remove invalid salary rows

    df = df[
        df["salary"].notna()
    ]


    # Convert date column

    df["hire_date"] = pd.to_datetime(
        df["hire_date"],
        errors="coerce"
    )


    # Remove invalid dates

    df = df[
        df["hire_date"].notna()
    ]


    return df