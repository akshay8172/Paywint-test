

import dao
from model import Expense, Filter, Total


def post_expense(expense: Expense)-> bool:
    return dao.post_expense(expense)


def get_expenses() -> Expense:
    return dao.get_expenses()


def get_expenses_by_filter(filter: Filter) -> Expense:
    return dao.get_expenses_by_filter(filter)

def get_total_expense() -> Total:
    return dao.get_total_expense()

