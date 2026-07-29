from io import BytesIO
import logging

import pandas as pd
from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    Query,
    UploadFile,
    status,
)
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db
from ..dependencies import get_current_user
from ..models import User
from ..utils import clean_dataframe

logger = logging.getLogger(__name__)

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
    current_user: User = Depends(get_current_user),
):
    skip = (page - 1) * per_page

    try:
        return crud.get_employees(
            db=db,
            skip=skip,
            limit=per_page,
            department=department,
            status=status,
        )

    except SQLAlchemyError as error:
        logger.exception("Database error while fetching employees")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to fetch employee data.",
        ) from error


@router.post("/upload")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A CSV file is required",
        )

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only CSV files are allowed",
        )

    contents = await file.read()

    if not contents:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded CSV file is empty",
        )

    try:
        df = pd.read_csv(
            BytesIO(contents)
        )

    except pd.errors.EmptyDataError as error:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CSV file is empty.",
        ) from error

    except pd.errors.ParserError as error:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid CSV format.",
        ) from error

    except Exception as error:

        logger.exception("Unexpected error while reading CSV")

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unable to process uploaded CSV.",
        ) from error

    try:
        df = clean_dataframe(df)

    except ValueError as error:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    try:
        count = crud.create_many_employees(
            db,
            df,
        )

        return {
            "message": "Upload successful",
            "records_inserted": count,
        }

    except IntegrityError as error:

        logger.exception("Duplicate employee detected")

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Duplicate employee data found.",
        ) from error

    except SQLAlchemyError as error:

        logger.exception("Database error while uploading CSV")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error occurred.",
        ) from error


@router.get(
    "/{employee_id}",
    response_model=schemas.EmployeeResponse,
)
def get_single_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    try:

        employee = crud.get_employee(
            db,
            employee_id,
        )

        if employee is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found",
            )

        return employee

    except SQLAlchemyError as error:

        logger.exception("Database error while fetching employee")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error occurred.",
        ) from error