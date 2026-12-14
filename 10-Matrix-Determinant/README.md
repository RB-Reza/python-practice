# Matrix Determinant and Invertibility (2x2 and 3x3)

This project is an extension of the previous Matrix Operations class. It expands the functionality to calculate determinants for both 2x2 and 3x3 matrices and uses that result to determine whether a matrix is invertible or singular.

## Features and Concepts Used
- Classes and Objects: Reuses and expands the Matrix class to store matrix data.
- Determinant Calculation:
  - For 2x2 matrices, uses the standard ad - bc formula.
  - For 3x3 matrices, applies Sarrus' rule by separating the positive and negative diagonal products into readable variables.
- Invertibility and Singularity: Implemented is_invertible() (returns True if determinant is not zero) and is_singular() (returns True if determinant is zero).
- Matrix Multiplication and Identity Check: Kept the previous methods to support 2x2 multiplication and identity matrix verification.
- Input Size Validation: Prints a message and returns None if a matrix size other than 2x2 or 3x3 is given.

## File Structure
- matrix_determinant.py: Contains the Matrix class and test cases for 2x2 and 3x3 matrices.

## How to Run
Ensure Python is installed on your system, then run:
python matrix_determinant.py
