from fastapi import APIRouter, FastAPI
from pydantic import BaseModel
from decimal import Decimal

from model import Expense, Filter, Total
import service

router = APIRouter()
app = FastAPI()



@router.post("/expenses/")
async def post_expense(expense : Expense)-> bool:
    return service.post_expense(expense)


@router.get("/expenses/get-expenses", response_model=Expense)
async def get_expense():
    return service.get_expenses()


@router.post("/expenses/month/{year}/{month}/", response_model=Expense)
async def get_expenses_by_filter(
    year: Filter
):
    return service.get_expenses_by_filter(year)

@router.get("/expenses/totals", response_model=Total)
async def get_total_expense():
    return service.get_total_expense()


