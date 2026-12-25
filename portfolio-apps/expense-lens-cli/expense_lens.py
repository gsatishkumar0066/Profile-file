"""ExpenseLens: Zero-dependency Python CLI for tracking expenses and budgets."""

from __future__ import annotations

import argparse
import csv
import sqlite3
from datetime import date
from pathlib import Path
from typing import Any


class ExpenseStore:
    """SQLite-backed store for expenses and category budgets."""

    def __init__(self, db_path: str | Path = "expenses.db") -> None:
        self.conn = sqlite3.connect(str(db_path))
        self.conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL CHECK(amount > 0),
                category TEXT NOT NULL,
                note TEXT NOT NULL DEFAULT '',
                spent_on TEXT NOT NULL
            )
            """
        )
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS budgets (
                category TEXT PRIMARY KEY,
                monthly_limit REAL NOT NULL CHECK(monthly_limit > 0)
            )
            """
        )
        self.conn.commit()

    def close(self) -> None:
        self.conn.close()

    def add_expense(
        self,
        amount: float,
        category: str,
        note: str = "",
        spent_on: str | None = None,
    ) -> dict[str, Any]:
        if amount <= 0:
            raise ValueError("Amount must be greater than 0.")
        clean_cat = category.strip().lower()
        if not clean_cat:
            raise ValueError("Category is required.")
        dt = spent_on or date.today().isoformat()
        cur = self.conn.execute(
            "INSERT INTO expenses (amount, category, note, spent_on) VALUES (?, ?, ?, ?)",
            (round(float(amount), 2), clean_cat, note.strip(), dt),
        )
        self.conn.commit()
        row = self.conn.execute("SELECT * FROM expenses WHERE id = ?", (cur.lastrowid,)).fetchone()
        return dict(row)

    def set_budget(self, category: str, monthly_limit: float) -> None:
        if monthly_limit <= 0:
            raise ValueError("Budget limit must be greater than 0.")
        clean_cat = category.strip().lower()
        self.conn.execute(
            """
            INSERT INTO budgets (category, monthly_limit) VALUES (?, ?)
            ON CONFLICT(category) DO UPDATE SET monthly_limit = excluded.monthly_limit
            """,
            (clean_cat, round(float(monthly_limit), 2)),
        )
        self.conn.commit()

    def list_expenses(self, month: str | None = None) -> list[dict[str, Any]]:
        if month:
            rows = self.conn.execute(
                "SELECT * FROM expenses WHERE spent_on LIKE ? ORDER BY spent_on DESC, id DESC",
                (f"{month}%",),
            ).fetchall()
        else:
            rows = self.conn.execute(
                "SELECT * FROM expenses ORDER BY spent_on DESC, id DESC"
            ).fetchall()
        return [dict(r) for r in rows]

    def monthly_summary(self, month: str) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            """
            SELECT e.category, ROUND(SUM(e.amount), 2) AS spent, b.monthly_limit
            FROM expenses e
            LEFT JOIN budgets b ON b.category = e.category
            WHERE e.spent_on LIKE ?
            GROUP BY e.category
            ORDER BY spent DESC
            """,
            (f"{month}%",),
        ).fetchall()
        summary = []
        for r in rows:
            limit = r["monthly_limit"]
            spent = float(r["spent"])
            remaining = round(limit - spent, 2) if limit is not None else None
            summary.append(
                {
                    "category": r["category"],
                    "spent": spent,
                    "budget": limit,
                    "remaining": remaining,
                }
            )
        return summary

    def export_csv(self, output_path: str | Path, month: str | None = None) -> int:
        rows = self.list_expenses(month=month)
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "spent_on", "category", "amount", "note"])
            writer.writeheader()
            writer.writerows(rows)
        return len(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Track expenses, budgets, and monthly reports.")
    parser.add_argument("--db", default="expenses.db", help="Path to SQLite database file.")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Record a new expense.")
    add_p.add_argument("amount", type=float)
    add_p.add_argument("category")
    add_p.add_argument("--note", default="")
    add_p.add_argument("--date", default=None, help="ISO date YYYY-MM-DD")

    budget_p = sub.add_parser("budget", help="Set monthly budget for a category.")
    budget_p.add_argument("category")
    budget_p.add_argument("limit", type=float)

    list_p = sub.add_parser("list", help="List expenses.")
    list_p.add_argument("--month", default=None, help="Filter by YYYY-MM")

    sum_p = sub.add_parser("summary", help="Show category totals vs budgets.")
    sum_p.add_argument("--month", default=date.today().strftime("%Y-%m"), help="YYYY-MM")

    exp_p = sub.add_parser("export", help="Export expenses to CSV.")
    exp_p.add_argument("output", help="Destination CSV file path")
    exp_p.add_argument("--month", default=None, help="Filter by YYYY-MM")

    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    store = ExpenseStore(args.db)
    try:
        if args.command == "add":
            item = store.add_expense(args.amount, args.category, note=args.note, spent_on=args.date)
            print(f"Added #{item['id']}: {item['category']} | {item['amount']:.2f} on {item['spent_on']}")
        elif args.command == "budget":
            store.set_budget(args.category, args.limit)
            print(f"Set monthly budget for '{args.category.lower()}' to {args.limit:.2f}")
        elif args.command == "list":
            rows = store.list_expenses(month=args.month)
            if not rows:
                print("No expenses found.")
                return
            for r in rows:
                print(f"#{r['id']:<3} {r['spent_on']}  {r['category']:<12} {r['amount']:>8.2f}  {r['note']}")
        elif args.command == "summary":
            rows = store.monthly_summary(args.month)
            if not rows:
                print(f"No expenses recorded for {args.month}.")
                return
            print(f"Summary for {args.month}:")
            print(f"{'Category':<14} {'Spent':>10} {'Budget':>10} {'Remaining':>10}")
            print("-" * 48)
            for r in rows:
                budget_str = f"{r['budget']:.2f}" if r["budget"] is not None else "-"
                rem_str = f"{r['remaining']:.2f}" if r["remaining"] is not None else "-"
                print(f"{r['category']:<14} {r['spent']:>10.2f} {budget_str:>10} {rem_str:>10}")
        elif args.command == "export":
            count = store.export_csv(args.output, month=args.month)
            print(f"Exported {count} expense(s) to {args.output}")
    finally:
        store.close()


if __name__ == "__main__":
    main()
