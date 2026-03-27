# File-Based Average Calculator (Exception Handling Assessment)

## Problem Statement

Write a function named `compute_average(filename)` that:

1.  Accepts a file name as input\
2.  Reads the file, which contains one value per line\
3.  Returns the average of all valid numbers in the file

------------------------------------------------------------------------

## Requirements

### 1. File Handling Errors

-   If the file does not exist, return: "Error: File not found"

### 2. Data Errors

-   If a line contains invalid data (non-numeric), ignore it
-   Continue processing remaining lines

### 3. Empty / No Valid Data

-   If no valid numbers are found, return: "Error: No valid numbers in
    file"

### 4. General Errors

-   Handle any unexpected exception: "Error: Something went wrong"

------------------------------------------------------------------------

## Example File Content

10 20 abc 30 xyz

Valid numbers: 10, 20, 30\
Average: 20.0

------------------------------------------------------------------------

## Example Outputs

-   compute_average("data.txt") → 20.0\
-   compute_average("missing.txt") → "Error: File not found"\
-   File with only invalid data → "Error: No valid numbers in file"

------------------------------------------------------------------------

## Constraints

-   Use try-except appropriately\
-   Do not stop execution due to bad lines\
-   Ensure clean and readable code

------------------------------------------------------------------------

## Bonus (Optional)

-   Print number of skipped invalid lines\
-   Use finally to log completion

------------------------------------------------------------------------

## Evaluation Focus

-   Proper use of multiple except blocks\
-   Correct placement of try-except\
-   Graceful handling of edge cases\
-   Code readability
