# Simple Command-Line Banking System

This project is a text-based banking application developed in Python. It was built to practice Object-Oriented Programming (OOP) concepts, modular code structure, and handling user inputs.

## Features and Concepts Used
- Modularity and Imports: The project is divided into two files. The main logic is in main.py, while the SavingsAccount class is defined in bank.py and imported as a module.
- Classes and Objects: A SavingsAccount class is used to create bank accounts with specific names and balances.
- Dictionary Data Structure: A global dictionary (all_accounts) is used to store and manage multiple account objects, using the account holder's name as the key.
- Methods: The account class includes methods for depositing and withdrawing money, which updates the account balance.
- Conditional Logic and Loops: A while loop combined with if-elif-else statements creates an interactive menu for the user to navigate through different options.
- Error Prevention: Basic validation is added to check if an account exists before allowing deposits or withdrawals, printing a clear message if it does not.

## File Structure
- main.py: Contains the main menu, user input handling, and the application loop.
- bank.py: Contains the SavingsAccount class and its core methods.

## How to Run
Ensure Python is installed on your system and both files are in the same directory. Run the main file using the following command:
python main.py
