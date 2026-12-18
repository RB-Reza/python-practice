# Vector Dot Product and Projection

This module contains basic vector algebra functions implemented in Python without external libraries. It focuses on the inner product concepts before moving to 3D cross products.

## Functions
- dot_product(v1, v2): Computes the dot product of two vectors of equal length using zip.
- are_orthogonal(v1, v2): Returns True if the dot product is close to zero (tolerance 1e-9), indicating the vectors are perpendicular.
- project_vector(v, u): Projects vector v onto vector u using the formula (v . u) / (u . u) * u.

## Notes
- Length mismatches are checked and handled with a printed error message.
- Floating-point comparisons use a small epsilon to avoid precision issues.

## How to Run
Run the script directly to see the sample outputs:
python dot_projection.py
