
from utils.cleaning import (
    load_dataset,
    clean_dataset,
    save_cleaned_data
)

df = load_dataset("data/superstore.csv")

cleaned_df, report = clean_dataset(df)

save_cleaned_data(
    cleaned_df,
    "data/cleaned_superstore.csv"
)

print("\nDATA QUALITY REPORT")

for key, value in report.items():
    print(f"{key}: {value}")

print("\nCLEANED DATA PREVIEW")
print(cleaned_df.head())
