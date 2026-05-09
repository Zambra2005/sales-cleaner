import pandas as pd

# ---- EXTRACT ----
# Read the messy CSV
df = pd.read_csv("sales_raw.csv")

print("BEFORE CLEANING:")
print(f"Total rows: {len(df)}")
print(df)

import pandas as pd

# ---- EXTRACT ----
df = pd.read_csv("sales_raw.csv")

print("BEFORE CLEANING:")
print(f"Total rows: {len(df)}")

# ---- TRANSFORM ----

# 1. Standardize text columns to lowercase
df["product"] = df["product"].str.lower().str.strip()
df["category"] = df["category"].str.lower().str.strip()
df["city"] = df["city"].str.lower().str.strip()
df["seller"] = df["seller"].str.lower().str.strip()

# 2. Remove rows with missing price
df = df.dropna(subset=["price"])

"""
coerce
It means "if you can't convert it, don't crash — just replace it with NaN"
"""
# 3. Convert quantity to numeric, invalid values become NaN
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

# 4. Remove rows with negative or missing quantity
df = df[df["quantity"] > 0]

# 5. Fix date format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 6. Remove rows where date couldn't be parsed
df = df.dropna(subset=["date"])

# 7. Remove rows with missing product name
df = df[df["product"].str.len() > 0]

# 8. Calculate total sale per row
df["total"] = df["price"].astype(float) * df["quantity"]

df["category"] = df["category"].fillna("unknown")
df["seller"] = df["seller"].fillna("unknown")
df["city"] = df["city"].fillna("unknown")

print("\nAFTER CLEANING:")
print(f"Total rows: {len(df)}")
# 
print("\n--- CLEANING SUMMARY ---")
print(f"Rows before cleaning: 45")
print(f"Rows after cleaning: {len(df)}")
print(f"Rows removed: {45 - len(df)}")
print(f"\nTotal revenue: ${df['total'].sum():.2f}")
print(f"Best selling product: {df.groupby('product')['quantity'].sum().idxmax()}")
print(f"Top seller: {df.groupby('seller')['total'].sum().idxmax()}")
print(f"Top city: {df.groupby('city')['total'].sum().idxmax()}")