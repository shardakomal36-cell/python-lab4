# FPL19 – NumPy Array Analyzer

## Objective
To create and analyze a NumPy array using Python and perform basic array operations.

## Requirements
- Python 3
- NumPy library

## Program Features
1. Accepts the number of elements from the user.
2. Creates a NumPy array.
3. Displays maximum and minimum values.
4. Calculates the mean up to two decimal places.
5. Displays elements at odd indices using slicing.
6. Adds 5 to every element using vectorized operations.

## Source Code
File: `FPL19.py`

## Sample Test Cases

### Test Case 1
**Input:**
```text
5
10 20 30 40 50
```

**Output:**
```text
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at odd indices: [20 40]
Array after adding 5: [15 25 35 45 55]
```

### Test Case 2
**Input:**
```text
6
-10 0 5 -5 20 10
```

**Output:**
```text
Maximum: 20
Minimum: -10
Mean: 3.33
Elements at odd indices: [ 0 -5 10]
Array after adding 5: [-5  5 10  0 25 15]
```

### Test Case 3
**Input:**
```text
8
2 4 6 8 10 12 14 16
```

**Output:**
```text
Maximum: 16
Minimum: 2
Mean: 9.00
Elements at odd indices: [ 4  8 12 16]
Array after adding 5: [ 7  9 11 13 15 17 19 21]
```

## Conclusion
The NumPy Array Analyzer successfully performs statistical operations, array slicing, and vectorized addition using NumPy.
---

# FPL20 – Pandas Filtering and Sorting

## Objective
To read student records into a Pandas DataFrame, filter eligible students, and sort them according to marks and names.

## Eligibility Criteria
- Marks must be at least 60.
- Attendance must be at least 75%.

Both conditions must be satisfied.

## Program Features
1. Reads student names, marks, and attendance.
2. Stores records in a Pandas DataFrame.
3. Filters eligible students.
4. Sorts marks in descending order.
5. Sorts names alphabetically when marks are equal.
6. Displays the total number of eligible students.
7. Displays `No Eligible Students` when nobody qualifies.

## Source Code
File: `FPL20.py`

## Sample Test Cases

### Test Case 1 – Eligible Students

**Input:**
```text
5
Aman 85 90
Riya 55 80
Karan 72 78
Neha 90 95
Priya 65 70
```

**Output:**
```text
 Name  Marks  Attendance
 Neha     90          95
 Aman     85          90
Karan     72          78
Total Eligible Students: 3
```

### Test Case 2 – No Eligible Students

**Input:**
```text
4
Aman 45 90
Riya 55 80
Karan 59 95
Neha 50 60
```

**Output:**
```text
No Eligible Students
```

### Test Case 3 – Tied Marks

**Input:**
```text
5
Riya 80 90
Aman 80 85
Karan 70 80
Neha 80 95
Priya 60 75
```

**Output:**
```text
 Name  Marks  Attendance
 Aman     80          85
 Neha     80          95
 Riya     80          90
Karan     70          80
Priya     60          75
Total Eligible Students: 5
```

## Conclusion
The program successfully uses Pandas DataFrames to filter and sort student records based on marks and attendance requirements.
## FPL21: Missing-Value Cleaning and Group Summary

### Objective
To use Pandas for handling missing values, calculating category-wise means, and saving cleaned records into a CSV file.

### Program Features
- Reads category-value records from user input.
- Converts values into numeric data.
- Identifies missing values represented by `NA`.
- Fills missing values using the mean of their respective categories.
- Displays the number of missing values filled.
- Calculates category-wise averages in alphabetical order.
- Displays averages with exactly two decimal places.
- Saves cleaned records in `cleaned_data.csv`.

### Sample Test Case 1: Missing Values

**Input**
```text
6
Food 10
Food NA
Food 20
Travel 30
Travel NA
Travel 60
```

**Output**
```text
Missing values filled: 2
Category Averages:
Food: 15.00
Travel: 45.00
```

### Sample Test Case 2: No Missing Values

**Input**
```text
4
Books 20
Books 40
Games 60
Games 80
```

**Output**
```text
Missing values filled: 0
Category Averages:
Books: 30.00
Games: 70.00
```

### Sample Test Case 3: Multiple Categories

**Input**
```text
7
A 10
B 20
A NA
C 30
B NA
C 60
A 30
```

**Output**
```text
Missing values filled: 2
Category Averages:
A: 20.00
B: 20.00
C: 45.00
```

### Generated File
- `cleaned_data.csv` — contains the cleaned category-value records.

### Conclusion
Successfully implemented missing-value handling and category-wise summary calculations using Pandas.
## FPL22: Sales Visualization with Matplotlib and Seaborn

### Objective
To create sales visualizations using Matplotlib and Seaborn with Pandas DataFrame.

### Program Features
- Reads labelled sales values from user input.
- Creates a Pandas DataFrame.
- Generates a Matplotlib line chart saved as `sales_line.png`.
- Generates a Seaborn bar chart saved as `sales_bar.png`.
- Preserves input order in both charts.
- Calculates total sales.
- Identifies the label with the highest sales.
- Selects the first record when highest sales values are tied.
- Displays sales totals with exactly two decimal places.

### Sample Test Case 1

**Input**
```text
4
January 1000
February 1500
March 1200
April 1800
```

**Output**
```text
Total Sales: 5500.00
Highest Sales: April
```

### Sample Test Case 2: Tied Highest Sales

**Input**
```text
5
North 2000
South 3000
East 3000
West 1500
Central 2500
```

**Output**
```text
Total Sales: 12000.00
Highest Sales: South
```

### Sample Test Case 3: Decimal Values

**Input**
```text
3
ProductA 500.50
ProductB 750.25
ProductC 250.75
```

**Output**
```text
Total Sales: 1501.50
Highest Sales: ProductB
```

### Generated Charts
- `sales_line.png` — Matplotlib line chart.
- `sales_bar.png` — Seaborn bar chart.

**Charts generated using: Sample Test Case 1.**

### Conclusion
Successfully created sales visualizations and calculated sales summaries using Pandas, Matplotlib, and Seaborn.
## FPL23: Student Performance Analytics

### Objective
To analyse student marks and attendance using Pandas and generate a CSV performance report.

### Program Features
- Reads student names, three subject marks, and attendance.
- Calculates individual student averages.
- Calculates the class average.
- Identifies the student with the highest average.
- Selects the first student when topper averages are tied.
- Checks pass criteria: every subject mark must be at least 40 and attendance must be at least 75%.
- Displays the number of students who pass.
- Displays failed student names in input order, or None if everyone passes.
- Saves all records, averages, and results in `student_report.csv`.
- Uses unrounded averages for comparisons and displays averages to two decimal places.

### Sample Test Case 1: Normal Performance

**Input**
```text
4
Aman 80 85 90 90
Riya 70 75 80 85
Karan 35 80 75 90
Neha 90 95 85 95
```

**Output**
```text
Class Average: 78.33
Topper: Neha
Students Passed: 3
Failed Students: Karan
```

### Sample Test Case 2: Topper Tie and Attendance Failure

**Input**
```text
5
Asha 90 90 90 90
Bharat 95 85 90 80
Charu 80 80 80 70
Deep 60 70 80 75
Esha 30 90 90 95
```

**Output**
```text
Class Average: 80.00
Topper: Asha
Students Passed: 3
Failed Students: Charu, Esha
```

### Sample Test Case 3: All Students Pass

**Input**
```text
3
Mira 80 80 80 90
Dev 70 75 80 75
Zoya 90 85 95 100
```

**Output**
```text
Class Average: 81.67
Topper: Zoya
Students Passed: 3
Failed Students: None
```

### Generated File
- `student_report.csv` — contains student records, subject marks, attendance, calculated averages, and Pass/Fail results.

### Conclusion
Successfully implemented student performance analysis using Pandas, including average calculations, pass/fail evaluation, topper identification, and CSV report generation.
## FPL24: Sales Data Analysis and Category Report

### Objective
To analyse sales records using Pandas and create a category-wise revenue report and Seaborn bar chart.

### Program Features
- Calculates revenue for each record using quantity × unit price.
- Calculates total revenue.
- Groups repeated product names and calculates total product revenue.
- Identifies the highest-revenue product.
- Selects the alphabetically first product when revenues tie.
- Displays category-wise revenue in alphabetical order.
- Saves the category summary in `category_report.csv`.
- Creates a Seaborn bar chart saved as `category_sales.png`.
- Displays revenue values with exactly two decimal places.

### Sample Test Case 1: Repeated Products

**Input**
```text
5
Laptop Electronics 2 500
Mouse Accessories 5 20
Laptop Electronics 1 500
Keyboard Accessories 3 50
Monitor Electronics 1 200
```

**Output**
```text
Total Revenue: 1950.00
Highest Revenue Product: Laptop
Category-wise Revenue:
Accessories: 250.00
Electronics: 1700.00
```

### Sample Test Case 2: Tied Product Revenue

**Input**
```text
4
Apple Phones 2 500
Samsung Phones 1 1000
Sony Audio 2 300
Boat Audio 3 200
```

**Output**
```text
Total Revenue: 3200.00
Highest Revenue Product: Apple
Category-wise Revenue:
Audio: 1200.00
Phones: 2000.00
```

### Sample Test Case 3: Decimal Prices

**Input**
```text
5
Pen Stationery 10 1.50
Notebook Stationery 5 4.00
Bottle Lifestyle 2 7.25
Bag Lifestyle 1 20.00
Eraser Stationery 5 0.50
```

**Output**
```text
Total Revenue: 72.00
Highest Revenue Product: Bag
Category-wise Revenue:
Lifestyle: 34.50
Stationery: 37.50
```

### Generated Files
- `category_report.csv` — category-wise revenue summary.
- `category_sales.png` — Seaborn bar chart of category revenue.

### Conclusion
Successfully implemented sales analysis using Pandas and Seaborn, including product-wise revenue calculation, category grouping, alphabetical tie-breaking, CSV reporting, and visualization.
