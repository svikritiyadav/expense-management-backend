from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Employee
from schemas import EmployeeCreate

router = APIRouter(
    prefix="/employee",
    tags=["Employee"]
)

@router.post("/")
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):

    new_employee = Employee(
    name=employee.name,
    email=employee.email,
    department=employee.department,
    country=employee.country
)


    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return {
        "message": "Employee created successfully",
        "employee_id": new_employee.id
    }