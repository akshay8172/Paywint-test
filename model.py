from pydantic import BaseModel
from decimal import Decimal

class Expense(BaseModel):
    name: str
    amount: Decimal
    category: str


class Filter(BaseModel):
    year: str
    month: str

class Total(BaseModel):
    expenses: Decimal
    total_salary: Decimal
    remaining_amount: Decimal