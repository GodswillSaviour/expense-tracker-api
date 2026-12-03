from pydantic import BaseModel
from datetime import date

class ExpenseCreate(BaseModel):
    description: str
    amount: int
    category: str
    expense_date: date | None = None


class ExpenseRead(ExpenseCreate):
    id: int



class ExpenseTotal(BaseModel):
    category: str
    total: int