from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

from fastapi import UploadFile, File
import pandas as pd
from io import BytesIO
from ..utils import clean_dataframe

router = APIRouter(prefix="/data", tags=["Data"])


@router.get("/", response_model=list[schemas.EmployeeResponse])
def get_all_data(
    page: int = 1,
    per_page: int = 10,
    department: str = None,
    status: str = None,
    db: Session = Depends(get_db),
):
    skip = (page - 1) * per_page

    return crud.get_employees(
        db,
        skip,
        per_page,
        department,
        status,
    )


@router.get("/{employee_id}", response_model=schemas.EmployeeResponse)
def get_single_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):
    employee = crud.get_employee(db, employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found",
        )

    return employee

@router.post("/upload")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )

    contents = await file.read()

    df = pd.read_csv(BytesIO(contents))

    df = clean_dataframe(df)

    count = crud.create_many_employees(db, df)

    return {
        "message": "Upload successful",
        "records_inserted": count
    }