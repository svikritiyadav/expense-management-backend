from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    name: str
    email: str
    department: str
    country: str


class EmployeeResponse(EmployeeCreate):
    id: int

    class Config:
        from_attributes = True

class ExpenseCreate(BaseModel):
    employee_id: int
    category: str
    amount: float
    currency: str
    description: str
    receipt: str

class ReimbursementCreate(BaseModel):
    expense_id: int
    manager_comment: str    