import argparse
import sys
from typing import List

from logic import add_expense, filter_expenses, summarize_expenses
from storage import load_expenses, save_expenses


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Personal expense tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new expense")
    add_parser.add_argument("--amount", required=True, type=float, help="Expense amount")
    add_parser.add_argument("--category", required=True, help="Expense category")
    add_parser.add_argument("--description", default="", help="Optional description")

    subparsers.add_parser("summary", help="Show spending summary")

    list_parser = subparsers.add_parser("list", help="List expenses")
    list_parser.add_argument("--category", default="", help="Optional category filter")

    return parser.parse_args()


def validate_amount(amount: float) -> float:
    if amount <= 0:
        raise ValueError("Amount must be a positive number")
    return amount


def validate_category(category: str) -> str:
    cleaned = category.strip()
    if not cleaned:
        raise ValueError("Category cannot be empty")
    return cleaned


def print_error(message: str) -> None:
    print(f"Error: {message}", file=sys.stderr)


def print_summary(total: float, breakdown: dict) -> None:
    print(f"Total spending: ${total:,.2f}")
    print("Category breakdown:")
    if not breakdown:
        print("  No expenses recorded.")
        return

    for category, amount in sorted(breakdown.items()):
        print(f"  {category}: ${amount:,.2f}")


def print_expenses(expenses: List[dict]) -> None:
    if not expenses:
        print("No expenses found.")
        return

    headers = ["ID", "Date", "Category", "Amount", "Description"]
    rows = [
        [
            str(expense.get("id", "")),
            str(expense.get("date", "")),
            str(expense.get("category", "")),
            f"${float(expense.get('amount', 0)):,.2f}",
            str(expense.get("description", "")),
        ]
        for expense in expenses
    ]

    column_widths = [max(len(row[idx]) for row in ([headers] + rows)) for idx in range(len(headers))]
    format_string = "  ".join(f"{{:<{width}}}" for width in column_widths)

    print(format_string.format(*headers))
    print(format_string.format(*["-" * width for width in column_widths]))

    for row in rows:
        print(format_string.format(*row))


def main() -> None:
    args = parse_args()

    try:
        if args.command == "add":
            amount = validate_amount(args.amount)
            category = validate_category(args.category)
            description = args.description.strip()
            expenses = load_expenses()
            add_expense(expenses, amount, category, description)
            save_expenses(expenses)
            print("Expense added.")
            return

        expenses = load_expenses()

        if args.command == "summary":
            total, breakdown = summarize_expenses(expenses)
            print_summary(total, breakdown)
            return

        if args.command == "list":
            category_filter = args.category.strip() or None
            filtered = filter_expenses(expenses, category_filter)
            print_expenses(filtered)
            return

        raise ValueError("Unknown command")

    except ValueError as exc:
        print_error(str(exc))
        sys.exit(1)
    except Exception as exc:
        print_error(f"Unexpected error: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
