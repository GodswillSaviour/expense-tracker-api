# Expense Tracker API

A FastAPI and SQLite project for recording expenses in naira. It supports
creating, listing, updating, and deleting expenses, filtering by category,
amount, or date range, and viewing spending totals by category.

## Run locally

```powershell
uv sync
uv run python -c "from database import create_tables; create_tables()"
uv run uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs to try the endpoints.