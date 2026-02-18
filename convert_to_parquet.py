import pandas as pd

# Read CSV
df = pd.read_csv("data/customers.csv")

# Write Parquet
df.to_parquet("data/customers.parquet", index=False)

print("Parquet file created successfully!")
