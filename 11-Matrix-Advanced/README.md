# Advanced Matrix Operations and Transformation Classification

This project is the final stage of my Matrix class implementation in Python. It extends the earlier work on matrix multiplication and determinants by adding general matrix multiplication, matrix powers, transposition, symmetry checks, orthogonality checks, and a basic classifier for geometric transformations.

## Features and Concepts Used
- General Matrix Multiplication: Supports matrices of different compatible dimensions using nested loops and dimension checks.
- **Matrix Power (power):** Computes A^n, including handling the identity matrix for n = 0 and repeated multiplication for n > 1.
- Transpose: Computes the transpose of a matrix and uses it in subsequent checks.
- Symmetry and Orthogonality: Checks if a matrix is symmetric (A == A^T) and orthogonal (A * A^T = I) using a small floating-point tolerance (1e-9).
- Determinant and Singularity: Keeps 2x2 and 3x3 determinant calculations to determine invertibility and singularity.
- Transformation Classification: Classifies 2x2 and 3x3 matrices as singular, rotation, reflection, or general based on determinant and orthogonality.

## File Structure
- matrix_advanced.py: Contains the complete Matrix class and test cases, including a 45-degree rotation matrix and a reflection matrix.

## How to Run
Ensure Python is installed on your system, then run:
python matrix_advanced.py
