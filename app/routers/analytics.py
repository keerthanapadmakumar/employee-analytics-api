from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..analytics import (
    get_summary,
    get_hiring_trends,
    get_status_summary
)


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/summary")
def summary(
    db: Session = Depends(get_db)
):
    return get_summary(db)



@router.get("/trends")
def trends(
    db: Session = Depends(get_db)
):
    return get_hiring_trends(db)



@router.get("/status")
def status(
    db: Session = Depends(get_db)
):
    return get_status_summary(db)