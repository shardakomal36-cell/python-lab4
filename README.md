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
