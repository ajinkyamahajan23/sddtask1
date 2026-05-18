import json
import os
from typing import Any, Dict, List

DB_FILENAME = "expenses.json"


def get_db_path() -> str:
    return os.path.join(os.getcwd(), DB_FILENAME)


def load_expenses() -> List[Dict[str, Any]]:
    path = get_db_path()
    if not os.path.exists(path):
        return []

    with open(path, "r", encoding="utf-8") as handle:
        try:
            data = json.load(handle)
        except json.JSONDecodeError as exc:
            raise ValueError("Corrupted expenses.json") from exc

    if not isinstance(data, list):
        raise ValueError("Corrupted expenses.json")

    for item in data:
        if not isinstance(item, dict):
            raise ValueError("Corrupted expenses.json")

    return data


def save_expenses(expenses: List[Dict[str, Any]]) -> None:
    if not isinstance(expenses, list):
        raise TypeError("Expenses must be a list")

    path = get_db_path()
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(expenses, handle, indent=2, ensure_ascii=False)
