from datetime import date
from typing import Dict, List, Optional, Tuple


def normalize_category(category: str) -> str:
    return category.strip()


def build_expense(amount: float, category: str, description: str = "") -> Dict[str, object]:
    return {
        "id": 0,
        "amount": float(amount),
        "category": normalize_category(category),
        "description": description.strip(),
        "date": date.today().isoformat(),
    }


def add_expense(
    expenses: List[Dict[str, object]],
    amount: float,
    category: str,
    description: str = "",
) -> Dict[str, object]:
    existing_ids = [expense.get("id", 0) for expense in expenses if isinstance(expense, dict)]
    next_id = max(existing_ids, default=0) + 1
    expense = build_expense(amount, category, description)
    expense["id"] = next_id
    expenses.append(expense)
    return expense


def summarize_expenses(expenses: List[Dict[str, object]]) -> Tuple[float, Dict[str, float]]:
    total = 0.0
    breakdown: Dict[str, float] = {}

    for expense in expenses:
        amount = float(expense.get("amount", 0))
        category = str(expense.get("category", "")).strip()
        total += amount
        breakdown[category] = breakdown.get(category, 0.0) + amount

    return total, breakdown


def filter_expenses(
    expenses: List[Dict[str, object]], category: Optional[str] = None
) -> List[Dict[str, object]]:
    if not category:
        return expenses

    query = category.strip().lower()
    return [
        expense
        for expense in expenses
        if str(expense.get("category", "")).strip().lower() == query
    ]
