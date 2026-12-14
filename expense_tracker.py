"""Core expense tracking logic plus an interactive CLI runner."""

from dataclasses import dataclass
import math


class ExpenseError(Exception):
    """Raised for invalid expense data or operations."""


@dataclass
class Expense:
    expense_id: int
    amount: float
    category: str
    note: str = ""


class ExpenseTracker:
    """In-memory expense tracker with validation and summary helpers."""

    def __init__(self) -> None:
        self._expenses: list[Expense] = []
        self._next_id: int = 1

    def add_expense(self, amount: float, category: str, note: str = "") -> Expense:
        if not math.isfinite(amount) or amount <= 0:
            raise ExpenseError("Amount must be a positive finite number.")
        cleaned_category = category.strip()
        if not cleaned_category:
            raise ExpenseError("Category cannot be empty.")
        cleaned_note = note.strip()

        expense = Expense(
            expense_id=self._next_id,
            amount=round(float(amount), 2),
            category=cleaned_category,
            note=cleaned_note,
        )
        self._expenses.append(expense)
        self._next_id += 1
        return expense

    def list_expenses(self) -> list[Expense]:
        return list(self._expenses)

    def delete_expense(self, expense_id: int) -> Expense:
        for index, expense in enumerate(self._expenses):
            if expense.expense_id == expense_id:
                return self._expenses.pop(index)
        raise ExpenseError(f"Expense #{expense_id} not found.")

    def total_spent(self, category: str | None = None) -> float:
        if category is None:
            return round(sum(e.amount for e in self._expenses), 2)
        target = category.strip().lower()
        if not target:
            raise ExpenseError("Category filter cannot be empty.")
        return round(
            sum(e.amount for e in self._expenses if e.category.lower() == target),
            2,
        )

    def summary_by_category(self) -> dict[str, float]:
        totals: dict[str, float] = {}
        for expense in self._expenses:
            totals[expense.category] = round(
                totals.get(expense.category, 0.0) + expense.amount, 2
            )
        return totals


def parse_amount(text: str) -> float:
    """Parse a positive finite float from user text."""
    try:
        value = float(text.strip())
    except (ValueError, AttributeError):
        raise ExpenseError(f"'{text}' is not a valid amount.") from None
    if not math.isfinite(value) or value <= 0:
        raise ExpenseError("Amount must be greater than zero.")
    return value


def parse_expense_id(text: str) -> int:
    """Parse a positive integer expense ID from user text."""
    try:
        value = int(text.strip())
    except (ValueError, AttributeError):
        raise ExpenseError(f"'{text}' is not a valid expense ID.") from None
    if value <= 0:
        raise ExpenseError("Expense ID must be a positive whole number.")
    return value


def format_expense(expense: Expense) -> str:
    note_part = f" ({expense.note})" if expense.note else ""
    return f"#{expense.expense_id} | {expense.category}: {expense.amount:.2f}{note_part}"


def run_cli() -> None:
    """Run an interactive expense tracker loop in the terminal/output window."""
    tracker = ExpenseTracker()
    print("Expense Tracker CLI")
    print("Commands: add | list | total | summary | delete | quit")

    while True:
        command = input("\nCommand: ").strip().lower()
        if command in ("quit", "q"):
            print("Goodbye!")
            break

        try:
            if command == "add":
                amount = parse_amount(input("Amount: "))
                category = input("Category: ")
                note = input("Note (optional): ")
                expense = tracker.add_expense(amount, category, note)
                print(f"Added: {format_expense(expense)}")

            elif command == "list":
                expenses = tracker.list_expenses()
                if not expenses:
                    print("No expenses recorded yet.")
                else:
                    for expense in expenses:
                        print(format_expense(expense))

            elif command == "total":
                cat = input("Category filter (leave blank for all): ").strip()
                if cat:
                    print(f"Total ({cat}): {tracker.total_spent(cat):.2f}")
                else:
                    print(f"Total spent: {tracker.total_spent():.2f}")

            elif command == "summary":
                totals = tracker.summary_by_category()
                if not totals:
                    print("No expenses to summarize.")
                else:
                    for cat, amt in totals.items():
                        print(f"{cat}: {amt:.2f}")

            elif command in ("delete", "remove", "del"):
                expense_id = parse_expense_id(input("Expense ID to delete: "))
                removed = tracker.delete_expense(expense_id)
                print(f"Deleted: {format_expense(removed)}")

            else:
                print("Unknown command. Try: add, list, total, summary, delete, quit")

        except ExpenseError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    run_cli()
