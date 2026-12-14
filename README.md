# Python Expense Tracker CLI

A command-line expense tracker in Python that records expenses by category, calculates overall and category-level totals, deletes entries, and validates inputs with unit tests.

## Problem
Basic expense scripts often allow negative or zero amounts, blank categories, or floating-point rounding drift when calculating totals. This project provides a modular tracker with input validation, consistent rounding, and unit test coverage.

## Setup
- Python 3.x installed locally (or a browser-based Python runner such as Programiz).
- No external packages required (uses Python's standard library `dataclasses`, `math`, and `unittest`).

## Methodology
- Modeled entries with an `Expense` dataclass and managed state inside `ExpenseTracker` (`add_expense`, `list_expenses`, `delete_expense`, `total_spent`, `summary_by_category`).
- Added `parse_amount`, `parse_expense_id`, and a custom `ExpenseError` exception to reject invalid inputs, blank categories, non-positive/non-finite numbers, and missing IDs.
- Kept interactive prompts (`run_cli`) separate from core tracking logic so totals, summaries, and edge cases can be verified directly in `test_expense_tracker.py`.

## Key Findings
- Centralizing validation and rounding (`round(..., 2)`) inside `ExpenseTracker` prevents silent calculation errors and keeps currency output consistent.
- Separating CLI prompts from core calculation methods makes testing category totals and error cases fast and reliable.

## How to Run
1. Download or clone the repository.
2. Open a terminal or command prompt inside the project folder.
3. Run the expense tracker CLI:
   ```bash
   python expense_tracker.py
