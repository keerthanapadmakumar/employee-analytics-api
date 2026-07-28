import pandas as pd


def clean_dataframe(df: pd.DataFrame):

    # remove duplicates
    df = df.drop_duplicates()


    # check required columns

    required_columns = [
    "employee_id",
    "name",
    "department",
    "salary",
    "status",
    "email"
]


    for column in required_columns:

        if column not in df.columns:
            raise ValueError(
                f"Missing column: {column}"
            )


    # department cleaning

    df["department"] = (
        df["department"]
        .fillna("Unknown")
        .str.strip()
    )


    # status cleaning

    df["status"] = (
        df["status"]
        .fillna("active")
        .str.lower()
        .str.strip()
    )


    # salary conversion

    df["salary"] = pd.to_numeric(
        df["salary"],
        errors="coerce"
    )


    df = df[df["salary"].notna()]


    # handle optional hire_date

    if "hire_date" in df.columns:

        df["hire_date"] = pd.to_datetime(
            df["hire_date"],
            errors="coerce"
        )

    else:

        df["hire_date"] = None


    # email cleaning

    df["email"] = (
        df["email"]
        .str.lower()
        .str.strip()
    )


    return df