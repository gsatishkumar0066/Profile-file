# ExpenseLens CLI

A zero-dependency Python command-line tool for tracking personal expenses, setting monthly category budgets, and exporting reports to CSV.

## Features

- SQLite-backed persistence (no external database or packages required)
- Category budget limits with remaining balance tracking
- Month-based filtering and tabular terminal summaries
- One-command CSV export for spreadsheets or accounting tools
- Automated `unittest` suite and GitHub Actions CI

## Usage

```bash
# Set a monthly budget
python3 expense_lens.py budget food 300

# Record expenses
python3 expense_lens.py add 45.50 food --note "Weekly groceries" --date 2026-12-03
python3 expense_lens.py add 18.00 transit --note "Metro pass" --date 2026-12-05

# List expenses for a month
python3 expense_lens.py list --month 2026-12

# View budget summary
python3 expense_lens.py summary --month 2026-12

# Export to CSV
python3 expense_lens.py export exports/december.csv --month 2026-12
```

## Running Tests

```bash
python3 -m unittest discover -s tests -v
```
