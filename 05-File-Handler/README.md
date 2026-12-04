# Simple File Handler

This project is a command-line application designed to practice file input/output (I/O) operations in Python. It allows users to continuously write data to a text file and read the saved data back.

## Features and Concepts Used
- File Handling: Used the open() function with modes 'a' (append) and 'r' (read) to write to and read from a text file.
- **Context Manager (with statement):** Utilized the with open(...) as file: syntax to ensure files are properly and automatically closed after operations, preventing memory leaks.
- Loops: Implemented a while True loop to keep the application running until the user decides to exit.
- Error Handling: Used try-except blocks to handle FileNotFoundError gracefully if the user tries to view data before the file has been created.
- String Manipulation: Used the .strip() method to clean up newline characters when displaying the file contents.
- Relative Paths: Used a relative file path (file.txt) to ensure the code runs seamlessly on any operating system, rather than hardcoding a specific drive letter.

## How to Run
Ensure Python is installed on your system, then execute the script using the following command:
python main.py
