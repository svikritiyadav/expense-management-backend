from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from database import get_db
from models import Reimbursement, Expense
from schemas import ReimbursementCreate

router = APIRouter(
    prefix="/reimbursement",
    tags=["Reimbursement"]
)

@router.post("/")
def create_reimbursement(
    reimbursement: ReimbursementCreate,
    db: Session = Depends(get_db)
):
    expense = db.query(Expense).filter(
        Expense.id == reimbursement.expense_id
    ).first()

    if not expense:
        return {"message": "Expense not found"}

    if expense.status != "Approved":
        return {"message": "Expense is not approved yet"}

    new_reimbursement = Reimbursement(
        expense_id=reimbursement.expense_id,
        manager_comment=reimbursement.manager_comment,
        approved_at=datetime.utcnow()
    )

    db.add(new_reimbursement)
    db.commit()
    db.refresh(new_reimbursement)

    return {
        "message": "Reimbursement created successfully",
        "reimbursement_id": new_reimbursement.id
    }

