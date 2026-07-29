from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import AuditLog

router = APIRouter(
    prefix="/audit",
    tags=["Audit"]
)

@router.get("/")
def get_audit_logs(db: Session = Depends(get_db)):
    logs = db.query(AuditLog).all()
    return logs