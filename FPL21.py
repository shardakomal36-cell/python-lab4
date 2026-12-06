
import pandas as pd

n = int(input())

records = []

for i in range(n):
    category, value = input().split()
    records.append({
        "Category": category,
        "Value": value
    })

df = pd.DataFrame(records)

# Convert values into numeric data.
# NA is automatically converted into NaN.
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

# Count missing values before filling.
missing_count = df["Value"].isna().sum()

# Fill missing values using the mean of their category.
df["Value"] = df.groupby("Category")["Value"].transform(
    lambda group: group.fillna(group.mean())
)

# Save cleaned records.
df.to_csv("cleaned_data.csv", index=False)

# Display results.
print("Missing values filled:", missing_count)
print("Category Averages:")

averages = df.groupby("Category")["Value"].mean().sort_index()

for category, average in averages.items():
    print(f"{category}: {average:.2f}")

