import csv
import tempfile
import unittest
from pathlib import Path

from expense_lens import ExpenseStore


class TestExpenseStore(unittest.TestCase):
    def setUp(self) -> None:
        self.store = ExpenseStore(":memory:")

    def tearDown(self) -> None:
        self.store.close()

    def test_add_and_monthly_summary(self) -> None:
        self.store.set_budget("food", 300.0)
        self.store.add_expense(45.5, "Food", note="Groceries", spent_on="2026-12-03")
        self.store.add_expense(19.5, "food", note="Lunch", spent_on="2026-12-10")
        self.store.add_expense(120.0, "travel", note="Train", spent_on="2026-11-28")

        summary = self.store.monthly_summary("2026-12")
        self.assertEqual(len(summary), 1)
        self.assertEqual(summary[0]["category"], "food")
        self.assertEqual(summary[0]["spent"], 65.0)
        self.assertEqual(summary[0]["remaining"], 235.0)

    def test_rejects_non_positive_amount(self) -> None:
        with self.assertRaises(ValueError):
            self.store.add_expense(0, "food")

    def test_export_csv(self) -> None:
        self.store.add_expense(25.0, "books", note="Python guide", spent_on="2026-12-15")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "report.csv"
            count = self.store.export_csv(out, month="2026-12")
            self.assertEqual(count, 1)
            with out.open(encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(rows[0]["category"], "books")
            self.assertEqual(rows[0]["note"], "Python guide")


if __name__ == "__main__":
    unittest.main()
