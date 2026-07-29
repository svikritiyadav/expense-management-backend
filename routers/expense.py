from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Expense
from schemas import ExpenseCreate

router = APIRouter(
    prefix="/expense",
    tags=["Expense"]
)

@router.post("/")
def create_expense(expense: ExpenseCreate, db: Session = Depends(get_db)):

    new_expense = Expense(
        employee_id=expense.employee_id,
        category=expense.category,
        amount=expense.amount,
        currency=expense.currency,
        description=expense.description,
        receipt=expense.receipt
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return {
        "message": "Expense created successfully",
        "expense_id": new_expense.id
    }
@router.get("/")
def get_all_expenses(db: Session = Depends(get_db)):
    expenses = db.query(Expense).all()
    return expenses
@router.get("/")
def get_all_expenses(db: Session = Depends(get_db)):
    expenses = db.query(Expense).all()
    return expenses
@router.get("/{expense_id}")
def get_expense(expense_id: int, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == expense_id).first()

    if not expense:
        return {"message": "Expense not found"}

    return expense