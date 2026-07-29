import logging

import pandas as pd
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .cache import get_cache, set_cache
from .models import Employee


logger = logging.getLogger(__name__)


def get_summary(db: Session):

    cached = get_cache("summary")

    if cached:
        return cached

    try:

        employees = db.query(Employee).all()

        if not employees:
            return {
                "message": "No employee data available"
            }

        df = pd.DataFrame(
            [
                {
                    "department": e.department,
                    "salary": e.salary,
                }
                for e in employees
            ]
        )

        df["salary"] = pd.to_numeric(df["salary"])

        summary = (
            df.groupby("department")
            .agg(
                headcount=("department", "count"),
                avg_salary=("salary", "mean"),
                total_spend=("salary", "sum"),
            )
            .round(2)
            .to_dict(orient="index")
        )

        for department in summary:

            summary[department]["headcount"] = int(
                summary[department]["headcount"]
            )

            summary[department]["avg_salary"] = float(
                summary[department]["avg_salary"]
            )

            summary[department]["total_spend"] = float(
                summary[department]["total_spend"]
            )

        set_cache(
            "summary",
            summary,
        )

        return summary

    except SQLAlchemyError as error:

        logger.exception(
            "Database error while generating department summary"
        )

        raise

    except Exception as error:

        logger.exception(
            "Unexpected error while generating summary"
        )

        raise


def get_hiring_trends(db: Session):

    cached = get_cache("trends")

    if cached:
        return cached

    try:

        employees = db.query(Employee).all()

        if not employees:
            return {
                "message": "No employee data available"
            }

        dates = [
            {
                "hire_date": e.hire_date
            }
            for e in employees
            if e.hire_date is not None
        ]

        if not dates:
            return {
                "message": "No hiring date information available"
            }

        df = pd.DataFrame(dates)

        df["hire_date"] = pd.to_datetime(
            df["hire_date"]
        )

        trends = (
            df.set_index("hire_date")
            .resample("ME")
            .size()
        )

        result = {
            str(date.date()): int(count)
            for date, count in trends.items()
        }

        set_cache(
            "trends",
            result,
        )

        return result

    except SQLAlchemyError:

        logger.exception(
            "Database error while generating hiring trends"
        )

        raise

    except Exception:

        logger.exception(
            "Unexpected error while generating hiring trends"
        )

        raise


def get_status_summary(db: Session):

    cached = get_cache("status")

    if cached:
        return cached

    try:

        employees = db.query(Employee).all()

        if not employees:
            return {
                "message": "No employee data available"
            }

        df = pd.DataFrame(
            [
                {
                    "status": e.status
                }
                for e in employees
            ]
        )

        result = (
            df["status"]
            .value_counts()
            .to_dict()
        )

        set_cache(
            "status",
            result,
        )

        return result

    except SQLAlchemyError:

        logger.exception(
            "Database error while generating status summary"
        )

        raise

    except Exception:

        logger.exception(
            "Unexpected error while generating status summary"
        )

        raise