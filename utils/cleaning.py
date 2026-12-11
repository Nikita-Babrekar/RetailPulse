
import pandas as pd


def load_dataset(file_path):
    df = pd.read_csv(file_path, encoding="latin1")
    return df


def clean_dataset(df):

    original_rows = len(df)

    df = df.copy()

    df.columns = df.columns.str.strip()

    df.drop_duplicates(inplace=True)

    date_columns = ["Order Date", "Ship Date"]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    numeric_columns = [
        "Sales",
        "Profit",
        "Quantity",
        "Discount"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    missing_before = df.isnull().sum().sum()

    for column in ["Sales", "Profit", "Quantity"]:
        df[column] = df[column].fillna(0)

    for column in ["Category", "Sub-Category", "Region"]:
        df[column] = df[column].fillna("Unknown")

    df.dropna(
        subset=["Order Date", "Order ID"],
        inplace=True
    )

    invalid_rows = (
        (df["Sales"] < 0) |
        (df["Quantity"] <= 0)
    )

    invalid_count = int(invalid_rows.sum())

    df = df[~invalid_rows].copy()

    report = {
        "Original Rows": original_rows,
        "Final Rows": len(df),
        "Duplicates Removed": original_rows - len(df) - invalid_count,
        "Missing Values Initially": int(missing_before),
        "Invalid Records Removed": invalid_count,
        "Rows Removed": original_rows - len(df)
    }

    return df, report


def save_cleaned_data(df, output_path):
    df.to_csv(output_path, index=False)
    return output_path
