from fastapi import APIRouter

router = APIRouter(
    prefix="/manager",
    tags=["Manager"]
)

@router.get("/")
def get_manager():
    return {
        "message": "Manager API working"
    }
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Expense

router = APIRouter(
    prefix="/manager",
    tags=["Manager"]
)

@router.put("/approve/{expense_id}")
def approve_expense(expense_id: int, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == expense_id).first()

    if not expense:
        return {"message": "Expense not found"}

    expense.status = "Approved"

    db.commit()
    db.refresh(expense)

    return {
        "message": "Expense Approved Successfully",
        "expense": expense
    }