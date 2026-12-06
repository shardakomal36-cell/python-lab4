
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for i in range(n):
    product, category, quantity, price = input().split()

    records.append({
        "Product": product,
        "Category": category,
        "Quantity": int(quantity),
        "UnitPrice": float(price)
    })

df = pd.DataFrame(records)

# Calculate revenue for each record
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Calculate total revenue
total_revenue = df["Revenue"].sum()
print(f"Total Revenue: {total_revenue:.2f}")

# Calculate product-wise revenue
product_revenue = (
    df.groupby("Product")["Revenue"]
    .sum()
    .reset_index()
    .sort_values(
        by=["Revenue", "Product"],
        ascending=[False, True]
    )
)

highest_product = product_revenue.iloc[0]["Product"]
print(f"Highest Revenue Product: {highest_product}")

# Calculate category-wise revenue in alphabetical order
category_report = (
    df.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Category")
)

print("Category-wise Revenue:")
for _, row in category_report.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")
csv_report = category_report.copy()
csv_report["Revenue"] = csv_report["Revenue"].map(
    lambda value: f"{value:.2f}"
)
csv_report.to_csv("category_report.csv", index=False)

# Create Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(
    data=category_report,
    x="Category",
    y="Revenue"
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()

