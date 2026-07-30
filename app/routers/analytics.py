import logging

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from ..analytics import (
    get_hiring_trends,
    get_status_summary,
    get_summary,
)
from ..database import get_db
from ..dependencies import get_current_user
from ..models import User


logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)


@router.get("/summary")
def summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return get_summary(db)

    except SQLAlchemyError as error:

        logger.exception(
            "Database error while retrieving department summary"
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to generate department summary.",
        ) from error

    except Exception as error:

        logger.exception(
            "Unexpected error while generating department summary"
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unexpected error occurred.",
        ) from error


@router.get("/trends")
def trends(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return get_hiring_trends(db)

    except SQLAlchemyError as error:

        logger.exception(
            "Database error while retrieving hiring trends"
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to generate hiring trends.",
        ) from error

    except Exception as error:

        logger.exception(
            "Unexpected error while generating hiring trends"
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unexpected error occurred.",
        ) from error


@router.get("/status")
def employee_status(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return get_status_summary(db)

    except SQLAlchemyError as error:

        logger.exception(
            "Database error while retrieving employee status summary"
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to generate status summary.",
        ) from error

    except Exception as error:

        logger.exception(
            "Unexpected error while generating status summary"
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unexpected error occurred.",
        ) from error