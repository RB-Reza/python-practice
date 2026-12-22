# 13. Vector 3D Cross Product and Analysis

This project covers 3D cross product calculations and extends them with vector validation and collinearity analysis. All functions are kept in a single module and built step by step.

## Connection to Previous Steps

In 12-Vector-Dot-Projection, the project handled dot product, orthogonality checking, and vector projection for general-length vectors. This project moves to 3D vector operations, adds the cross product and parallelogram area, and then builds validation and analysis on top of those functions.

## Features and Concepts Used

- 3D vector length validation before indexing
- Cross product formula for three-dimensional vectors
- Computing vector magnitude using math.sqrt
- Calculating the area of a parallelogram from the cross product result
- Type checking with isinstance for list and tuple inputs
- Raising ValueError and TypeError for invalid inputs
- Detecting collinear vectors by checking whether the parallelogram area is close to zero
- Combining functions into a small analysis dictionary

## File Structure
