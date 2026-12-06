
import pandas as pd

n = int(input())

records = []

for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    records.append({
        "Name": name,
        "Subject1": int(m1),
        "Subject2": int(m2),
        "Subject3": int(m3),
        "Attendance": int(attendance)
    })

df = pd.DataFrame(records)

# Calculate individual averages
df["Average"] = df[
    ["Subject1", "Subject2", "Subject3"]
].mean(axis=1)

# Determine Pass or Fail
df["Result"] = (
    (df[["Subject1", "Subject2", "Subject3"]] >= 40).all(axis=1)
    & (df["Attendance"] >= 75)
).map({True: "Pass", False: "Fail"})

# Calculate class average
class_average = df["Average"].mean()

# idxmax selects the first student in case of a tie
topper_index = df["Average"].idxmax()
topper = df.loc[topper_index, "Name"]

# Count passing students
pass_count = (df["Result"] == "Pass").sum()

# Get failed student names in original order
failed_students = df.loc[df["Result"] == "Fail", "Name"].tolist()

if not failed_students:
    failed_students = ["None"]

# Display report
print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper}")
print(f"Students Passed: {pass_count}")
print("Failed Students:", ", ".join(failed_students))

# Save complete report
df.to_csv("student_report.csv", index=False)

