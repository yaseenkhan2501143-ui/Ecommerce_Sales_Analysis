
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("orders_raw.csv")

# Inspect the data
print("Dataset shape:", df.shape)

print("\nFirst 5 records:")
print(df.head())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())


# Remove duplicate orders
df = df.drop_duplicates(subset="order_id")

# Handle missing values
df["discount"] = df["discount"].fillna(0)
df["payment_method"] = df["payment_method"].fillna("Unknown")

# Check missing values after cleaning
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Convert date
df["order_date"] = pd.to_datetime(
    df["order_date"],
    dayfirst=True
)

# Check final dataset
print("\nCleaned dataset shape:", df.shape)

# Analyse delivered orders
delivered = df[df["order_status"] == "Delivered"]

print("\nTotal Revenue:", delivered["sales"].sum())
print("Total Profit:", delivered["profit"].sum())
print("Delivered Orders:", len(delivered))

# Monthly sales analysis
monthly_sales = delivered.groupby(
    delivered["order_date"].dt.to_period("M")
)["sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Create monthly sales chart
monthly_sales.plot(kind="line", figsize=(12, 5))
plt.title("Monthly E-commerce Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# Save cleaned data
df.to_csv("cleaned_orders.csv", index=False)
