from io import BytesIO

import pandas as pd
from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    Query,
    UploadFile,
)
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db
from ..utils import clean_dataframe


router = APIRouter(
    prefix="/data",
    tags=["Data"],
)


@router.get(
    "/",
    response_model=list[schemas.EmployeeResponse],
)
def get_all_data(
    page: int = Query(
        default=1,
        ge=1,
        description="Page number. Must be 1 or greater.",
    ),
    per_page: int = Query(
        default=10,
        ge=1,
        le=100,
        description="Number of records per page. Maximum is 100.",
    ),
    department: str | None = None,
    status: str | None = None,
    db: Session = Depends(get_db),
):
    skip = (page - 1) * per_page

    return crud.get_employees(
        db=db,
        skip=skip,
        limit=per_page,
        department=department,
        status=status,
    )


@router.post("/upload")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="A CSV file is required",
        )

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed",
        )

    contents = await file.read()

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="The uploaded CSV file is empty",
        )

    try:
        df = pd.read_csv(
            BytesIO(contents)
        )
    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail="Invalid CSV file",
        ) from error

    try:
        df = clean_dataframe(df)
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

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