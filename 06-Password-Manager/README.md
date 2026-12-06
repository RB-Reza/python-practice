# Simple Command-Line Password Manager

This project is a basic command-line password manager. It is designed to demonstrate the use of modular programming by separating the core logic into a dedicated module and importing it into the main script.

## Features and Concepts Used
- Modularity: Separated utility functions (generate_code and check_password) into a standalone file named security.py.
- Module Importing: Used import security as sc in main.py to access functions from the external file.
- Dictionary: Utilized a Python dictionary (vault) to securely store agent names as keys and their generated passwords as values during the program's runtime.
- Randomization: Used the random module to generate unique 4-digit passwords.
- Input Validation: Implemented a custom validation function to ensure the user-entered password is exactly 4 digits long and contains only numbers.
- Conditional Logic: Added strict access control mechanisms to prevent unauthorized access to agent data.

## File Structure
- main.py: The main entry point of the application. Handles user interface and menu logic.
- security.py: A custom module containing password generation and validation functions.

## How to Run
Ensure both files are in the same directory. Execute the main file using the following command:
python main.py
