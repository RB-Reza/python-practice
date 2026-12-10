# Vector Operations in Python (OOP Approach)

This project represents the intersection of my Python programming journey and my exploration of Linear Algebra. It demonstrates how to model mathematical vectors using Object-Oriented Programming (OOP) principles.

## Features and Concepts Used
- Classes and Objects: A custom Vector class is defined to represent mathematical vectors and their components.
- Object Initialization: The __init__ method initializes the vector with a list of components.
- Instance Methods:
  - add(): Performs element-wise addition of two vectors and returns a new Vector object.
  - magnitude(): Calculates the length (magnitude) of the vector using the square root of the sum of squares.
  - scale(): Multiplies the vector by a scalar value.
- Math Module: Imported the built-in math module to utilize the sqrt() function for calculating magnitude.
- String Representation: Implemented the __str__ method to provide a clean and readable output format when a vector object is printed.

## File Structure
- vector.py: Contains the Vector class and its associated mathematical methods.

## How to Run
Ensure Python is installed on your system. You can import the Vector class into another Python file to test its functionalities.
`python
# Example Usage
from vector import Vector

v1 = Vector([1, 2, 3])
v2 = Vector([4, 5, 6])

v3 = v1.add(v2)
print(v3) # Output: Vector => [5, 7, 9]
print(v1.magnitude()) # Output: 3.7416...
print(v1.scale(2)) # Output: Vector => [2, 4, 6]
