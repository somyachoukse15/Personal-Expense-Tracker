# Personal Expense Tracker

A beginner-friendly command-line application built with Python to record and manage daily expenses.

## Features

- Add expenses with a date, category, amount, and description.
- View all saved expenses.
- Search expenses by category.
- View total spending and category-wise summaries.
- Delete an expense using its ID.
- Store records in a CSV file so they remain available after closing the program.
- Validate amounts, dates, and menu choices.

## Requirements

- Python 3.8 or newer
- No external libraries are required.

## How to Run

1. Download or clone this repository.
2. Open the project folder in Notepad++ or your preferred editor.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python main.py
   ```

   On some Windows systems, use `py main.py`.

5. Follow the menu shown in the terminal.

## Data Storage

The program automatically creates an `expenses.csv` file in the same folder as `main.py` when it runs for the first time. Your expense records are stored locally in this file.

The CSV file is intentionally not included in GitHub because it may contain personal financial information.

## Concepts Practised

- Variables, conditions, loops, and functions
- Lists and dictionaries
- File handling
- CSV reading and writing
- Input validation
- Working with dates

## Future Improvements

- Edit an existing expense.
- Filter expenses by date range.
- Export monthly reports.
- Add a graphical user interface.
