
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read input
n = int(input())

records = []

for i in range(n):
    label, sales = input().split()
    records.append({
        "Label": label,
        "Sales": float(sales)
    })

# Create DataFrame
df = pd.DataFrame(records)

# Calculate total sales
total_sales = df["Sales"].sum()

# Find the first record with the highest sales
max_index = df["Sales"].idxmax()
highest_label = df.loc[max_index, "Label"]

# Display results
print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales: {highest_label}")

# Matplotlib line chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Label", y="Sales", order=df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

