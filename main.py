from fastapi import FastAPI

from database import engine
from models import Base

from routers.employee import router as employee_router
from routers.manager import router as manager_router
from routers.expense import router as expense_router
from routers.reimbursement import router as reimbursement_router
from routers.audit import router as audit_router

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Expense Reimbursement API"
)

app.include_router(employee_router)
app.include_router(manager_router)
app.include_router(expense_router)
app.include_router(reimbursement_router)
app.include_router(audit_router)

@app.get("/")
def home():
    return {"message": "Expense Reimbursement API"}