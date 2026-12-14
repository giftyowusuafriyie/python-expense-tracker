import unittest

from expense_tracker import (
    ExpenseError,
    ExpenseTracker,
    format_expense,
    parse_amount,
    parse_expense_id,
)


class TestParsingHelpers(unittest.TestCase):
    def test_valid_amount_and_id(self):
        self.assertEqual(parse_amount("  24.50 "), 24.5)
        self.assertEqual(parse_expense_id(" 3 "), 3)

    def test_invalid_amounts_rejected(self):
        for bad in ("", "abc", "0", "-10", "nan", "inf"):
            with self.subTest(amount=bad):
                with self.assertRaises(ExpenseError):
                    parse_amount(bad)

    def test_invalid_ids_rejected(self):
        for bad in ("", "abc", "0", "-1", "2.5"):
            with self.subTest(expense_id=bad):
                with self.assertRaises(ExpenseError):
                    parse_expense_id(bad)


class TestExpenseTracker(unittest.TestCase):
    def test_add_list_and_format(self):
        tracker = ExpenseTracker()
        e1 = tracker.add_expense(15.5, "  Food ", "Lunch")
        e2 = tracker.add_expense(8.0, "Transport")

        self.assertEqual(e1.expense_id, 1)
        self.assertEqual(e1.category, "Food")
        self.assertEqual(format_expense(e1), "#1 | Food: 15.50 (Lunch)")
        self.assertEqual(format_expense(e2), "#2 | Transport: 8.00")
        self.assertEqual(len(tracker.list_expenses()), 2)

    def test_rejects_empty_category_or_non_positive_amount(self):
        tracker = ExpenseTracker()
        with self.assertRaises(ExpenseError):
            tracker.add_expense(10.0, "   ")
        with self.assertRaises(ExpenseError):
            tracker.add_expense(0.0, "Food")
        with self.assertRaises(ExpenseError):
            tracker.add_expense(-5.0, "Food")

    def test_totals_and_category_summary(self):
        tracker = ExpenseTracker()
        tracker.add_expense(12.34, "Food")
        tracker.add_expense(7.66, "Food")
        tracker.add_expense(20.0, "Transport")

        self.assertEqual(tracker.total_spent(), 40.0)
        self.assertEqual(tracker.total_spent("food"), 20.0)
        self.assertEqual(
            tracker.summary_by_category(),
            {"Food": 20.0, "Transport": 20.0},
        )

    def test_delete_expense_and_missing_id(self):
        tracker = ExpenseTracker()
        e1 = tracker.add_expense(10.0, "Supplies")
        removed = tracker.delete_expense(e1.expense_id)
        self.assertEqual(removed.expense_id, 1)
        self.assertEqual(tracker.total_spent(), 0.0)

        with self.assertRaises(ExpenseError):
            tracker.delete_expense(99)


if __name__ == "__main__":
    unittest.main()
