
from utils.cleaning import load_dataset, clean_dataset
from utils.database import (
    create_database,
    execute_query,
    get_table_info,
    get_record_count
)

df = load_dataset("data/superstore.csv")

cleaned_df, report = clean_dataset(df)

create_database(cleaned_df)

print("\nDATABASE CREATED SUCCESSFULLY")

print("\nTABLE INFORMATION")
print(get_table_info())

print("\nTOTAL RECORDS")
print(get_record_count())

print("\nREGIONAL SALES ANALYSIS")

query = """
SELECT
    Region,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;
"""

result = execute_query(query)

print(result)

print("\nTOP 10 PRODUCTS")

query = """
SELECT
    "Product Name",
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY "Product Name"
ORDER BY Total_Sales DESC
LIMIT 10;
"""

print(execute_query(query))
