# CLI Expense Tracker

A command-line application to track personal expenses, built in Python.

## Features
- Add an expense (amount, category, date, optional description)
- View all recorded expenses
- View total amount spent
- View spending broken down by category
- Delete an expense
- Data persists between runs (saved to a local file)

## How to Run
1. Clone this repository: git clone https://github.com/ritak011/Expense-Tracker.git
2. Navigate into the folder: cd Expense-Tracker
3. Run the program: python tracker.py

## Tech Used
- Python (standard library only — no external dependencies)
- File I/O for data persistence
- `pytest` for unit testing

## What I Learned
Built this as my first project while learning Python — practiced functions, file handling, error handling with try/except, and basic testing with pytest.

## Possible Improvements
- Add date-range filtering for viewing expenses
- Export expenses to a formatted report
- Add a budget-limit warning feature