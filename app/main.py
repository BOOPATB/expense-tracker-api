from fastapi import FastAPI
from fastapi import FastAPI, HTTPException, Response, status

from .schemas import Expense, ExpenseCreate, ExpenseUpdate

# ... your existing app = FastAPI(...), root(), health() stay as they are ...

expenses: dict[int, Expense] = {}
next_id = 1



app =   FastAPI(
    title="My expense tracker API",
    description="This is a simple expense tracker API built with FastAPI.",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "Welcome to the expense tracker API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/expenses", response_model=Expense, status_code=status.HTTP_201_CREATED)
def create_expense(data: ExpenseCreate):
    global next_id
    expense = Expense(id=next_id, **data.model_dump())
    expenses[next_id] = expense
    next_id += 1
    return expense


@app.get("/expenses", response_model=list[Expense])
def list_expenses(category: str | None = None):
    items = list(expenses.values())
    if category:
        items = [e for e in items if e.category.lower() == category.lower()]
    return items


@app.get("/expenses/{expense_id}", response_model=Expense)
def get_expense(expense_id: int):
    if expense_id not in expenses:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expenses[expense_id]


@app.patch("/expenses/{expense_id}", response_model=Expense)
def update_expense(expense_id: int, data: ExpenseUpdate):
    if expense_id not in expenses:
        raise HTTPException(status_code=404, detail="Expense not found")
    updated = expenses[expense_id].model_copy(update=data.model_dump(exclude_unset=True))
    expenses[expense_id] = updated
    return updated


@app.delete("/expenses/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id: int):
    if expense_id not in expenses:
        raise HTTPException(status_code=404, detail="Expense not found")
    del expenses[expense_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)
