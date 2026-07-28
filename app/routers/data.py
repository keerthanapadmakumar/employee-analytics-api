from io import BytesIO

import pandas as pd
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db
from ..utils import clean_dataframe


router = APIRouter(
    prefix="/data",
    tags=["Data"]
)


@router.get("/", response_model=list[schemas.EmployeeResponse])
def get_all_data(
    page: int = 1,
    per_page: int = 10,
    department: str | None = None,
    status: str | None = None,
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


@router.post("/upload")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed",
        )

    contents = await file.read()

    try:
        df = pd.read_csv(BytesIO(contents))
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid CSV file",
        )

    df = clean_dataframe(df)

    count = crud.create_many_employees(
        db,
        df,
    )

    return {
        "message": "Upload successful",
        "records_inserted": count,
    }


@router.get(
    "/{employee_id}",
    response_model=schemas.EmployeeResponse,
)
def get_single_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):
    employee = crud.get_employee(
        db,
        employee_id,
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found",
        )

    return employee