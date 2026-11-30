# Simple Text-Based RPG Game

This project is a text-based role-playing game (RPG) developed in Python. It is an evolution of my previous programming exercises, designed to practice and implement more advanced programming concepts.

## Features and Concepts Used
- Functions: The combat logic is encapsulated in a reusable attack() function.
- Dictionaries: Character and monster attributes (health, damage, name) are managed using Python dictionaries.
- Error Handling: A try-except block is implemented to handle ValueError, ensuring the program does not crash if the user enters a non-numeric value.
- Control Flow: The game loop is controlled by a while loop combined with if-elif-else conditional statements.
- Randomization: The random module is used to generate dynamic damage and healing values for a more engaging experience.

## How to Play
1. Run the Python script.
2. Enter your hero's name.
3. Choose an action by typing the corresponding number:
   - 1: Attack the monster
   - 2: Defend and heal
   - 3: Exit the game
4. Defeat the monster before your health reaches zero.

## How to Run
Ensure Python is installed on your system, then execute the script using the following command:
python geme.py
