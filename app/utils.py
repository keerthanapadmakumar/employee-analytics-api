import pandas as pd


def clean_dataframe(df: pd.DataFrame):

    # Clean column names first.
    # This removes extra spaces and converts names to lowercase.
    df.columns = (
        df.columns
        .astype(str)
        .str.strip()
        .str.lower()
    )

    # employee_id is optional because PostgreSQL creates
    # its own database ID.
    required_columns = [
        "name",
        "department",
        "salary",
        "status",
        "email",
    ]

    # Check that all required columns exist.
    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing column(s): "
            + ", ".join(missing_columns)
        )

    # Remove completely duplicate rows.
    df = df.drop_duplicates()

    # Remove rows where name or email is missing.
    df = df.dropna(
        subset=[
            "name",
            "email",
        ]
    )

    # Clean names.
    df["name"] = (
        df["name"]
        .astype(str)
        .str.strip()
    )

    # Clean departments.
    df["department"] = (
        df["department"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
    )

    # Clean status.
    df["status"] = (
        df["status"]
        .fillna("active")
        .astype(str)
        .str.strip()
        .str.lower()
    )

    # Convert salary to a numeric value.
    df["salary"] = pd.to_numeric(
        df["salary"],
        errors="coerce",
    )

    # Remove rows with invalid or missing salary.
    df = df.dropna(
        subset=["salary"]
    )

    # Keep only non-negative salaries.
    df = df[
        df["salary"] >= 0
    ]

    # Clean email addresses.
    df["email"] = (
        df["email"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    # Remove duplicate email addresses.
    df = df.drop_duplicates(
        subset=["email"]
    )

    # Handle the optional hire_date column.
    if "hire_date" in df.columns:

        df["hire_date"] = pd.to_datetime(
            df["hire_date"],
            errors="coerce",
        )

    else:

        df["hire_date"] = pd.NaT

    # Reset row numbers after cleaning.
    df = df.reset_index(
        drop=True
    )

    return df