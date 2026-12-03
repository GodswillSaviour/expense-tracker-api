from fastapi import FastAPI, HTTPException
from datetime import date
from database import (
    delete_expense,
    insert_expense,
    read_expense,
    read_expense_totals,
    read_expenses,
    update_expense,
)
from schemas import ExpenseCreate, ExpenseRead, ExpenseTotal

app = FastAPI()


@app.post("/expenses/", response_model=ExpenseCreate)
def create_expense(expense: ExpenseCreate):
    insert_expense(**expense.model_dump(mode="json"))
    return expense


@app.get("/expenses/", response_model=list[ExpenseRead])
def get_expenses(
    category: str | None = None,
    amount: int | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
):
    rows = read_expenses(
        category=category,
        amount=amount,
        start_date=start_date.isoformat() if start_date is not None else None,
        end_date=end_date.isoformat() if end_date is not None else None,
    )

    all_expenses = []
    for expense_id, description, expense_amount, expense_category, expense_date in rows:
        all_expenses.append({
            "id": expense_id,
            "description": description,
            "amount": expense_amount,
            "category": expense_category,
            "expense_date": expense_date,
        })

    return all_expenses


@app.get("/expenses/summary", response_model=list[ExpenseTotal])
def get_expense_summary():
    totals = []

    for category, total in read_expense_totals():
        totals.append({"category": category, "total": total})

    return totals


@app.get("/expenses/{expense_id}", response_model=ExpenseRead)
def get_expense_by_id(expense_id: int):
    row = read_expense(expense_id)

    if row is None:
        raise HTTPException(status_code=404, detail="Expense not found")

    expense_id, description, amount, category, expense_date = row
    return {
        "id": expense_id,
        "description": description,
        "amount": amount,
        "category": category,
        "expense_date": expense_date,
    }


@app.put("/expenses/{expense_id}", response_model=ExpenseRead)
def replace_expense(expense_id: int, new_item: ExpenseCreate):
    updated = update_expense(expense_id, **new_item.model_dump(mode="json"))

    if not updated:
        raise HTTPException(status_code=404, detail="Expense not found")

    return {"id": expense_id, **new_item.model_dump()}


@app.delete("/expenses/{expense_id}", response_model=int)
def delete_expense_by_id(expense_id: int):
    deleted = delete_expense(expense_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Expense not found")

    return expense_id