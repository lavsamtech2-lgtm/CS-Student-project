# Simple Python Calculator

## Purpose

This is a beginner-friendly command-line calculator created for a Computer Science student project. It can add, subtract, multiply, and divide two numbers.

## Language

Python 3

## Project Files

- `src/calculator.py` contains the calculator functions and menu.
- `tests/test_calculator.py` contains tests for the calculator functions.

## How to Run

Open a terminal in the project folder and run:

```powershell
python src/calculator.py
```

Follow the menu, choose an operation, and enter two numbers.

## How to Run Tests

Open a terminal in the project folder and run:

```powershell
python -m unittest discover -s tests
```

## Simple Code Explanation

- `add`, `subtract`, `multiply`, and `divide` perform one basic calculation.
- `get_number` asks for a number and repeats until the input is valid.
- `calculate` chooses the correct calculation based on the operator.
- `main` displays the menu and runs the calculator until the user exits.
