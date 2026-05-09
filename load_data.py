import pandas as pd
import sqlite3

# ---- LOAD CLEAN DATA ----
# Run the cleaning script first to get the clean dataframe
df = pd.read_csv("sales_raw.csv")

# Apply same cleaning steps
df["product"] = df["product"].str.lower().str.strip()
df["category"] = df["category"].str.lower().str.strip()
df["city"] = df["city"].str.lower().str.strip()
df["seller"] = df["seller"].str.lower().str.strip()

df = df.dropna(subset=["price"])
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df = df[df["quantity"] > 0]
df["date"] = pd.to_datetime(df["date"], errors="coerce")

df = df.dropna(subset=["date"])
df = df[df["product"].str.len() > 0]

df["total"] = df["price"].astype(float) * df["quantity"]

df["category"] = df["category"].fillna("unknown")
df["seller"] = df["seller"].fillna("unknown")
df["city"] = df["city"].fillna("unknown")

# ---- CONNECT TO DATABASE ----
conn = sqlite3.connect("sales.db")

# ---- SAVE TO DATABASE ----
df.to_sql("sales", conn, if_exists="replace", index=False)
print("Data loaded into database successfully!")

# ---- QUERY THE DATABASE ----
print("\n--- BUSINESS INSIGHTS ---")

# Total revenue
query1 = pd.read_sql("SELECT SUM(total) as total_revenue FROM sales", conn)
print(f"Total revenue: ${query1['total_revenue'][0]:.2f}")

# Revenue by product
print("\nRevenue by product:")
query2 = pd.read_sql("""
    SELECT product, 
           SUM(quantity) as units_sold,
           SUM(total) as revenue
    FROM sales 
    GROUP BY product 
    ORDER BY revenue DESC
""", conn)
print(query2)

# Revenue by seller
print("\nRevenue by seller:")
query3 = pd.read_sql("""
    SELECT seller,
           COUNT(*) as transactions,
           SUM(total) as revenue
    FROM sales
    GROUP BY seller
    ORDER BY revenue DESC
""", conn)
print(query3)

# Revenue by city
print("\nRevenue by city:")
query4 = pd.read_sql("""
    SELECT city,
           SUM(total) as revenue
    FROM sales
    GROUP BY city
    ORDER BY revenue DESC
""", conn)
print(query4)

conn.close()
print("\nDone!")