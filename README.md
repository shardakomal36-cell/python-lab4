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
