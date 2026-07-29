import logging

import pandas as pd
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .models import Employee


logger = logging.getLogger(__name__)


def get_employees(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    department: str | None = None,
    status: str | None = None,
):
    try:

        query = db.query(Employee)

        if department:
            query = query.filter(
                Employee.department == department
            )

        if status:
            query = query.filter(
                Employee.status == status
            )

        return (
            query
            .order_by(Employee.id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    except SQLAlchemyError:

        logger.exception(
            "Failed to fetch employees"
        )

        raise


def get_employee(
    db: Session,
    employee_id: int,
):
    try:

        return (
            db.query(Employee)
            .filter(Employee.id == employee_id)
            .first()
        )

    except SQLAlchemyError:

        logger.exception(
            "Failed to fetch employee with id %s",
            employee_id,
        )

        raise


def create_many_employees(
    db: Session,
    df: pd.DataFrame,
):

    employees = []

    try:

        for _, row in df.iterrows():

            employee = Employee(
                name=row["name"],
                department=row["department"],
                salary=float(row["salary"]),
                status=row["status"],
                email=row["email"],
                hire_date=(
                    row["hire_date"]
                    if "hire_date" in df.columns
                    else None
                ),
            )

            employees.append(employee)

        db.add_all(employees)

        db.commit()

        return len(employees)

    except SQLAlchemyError:

        db.rollback()

        logger.exception(
            "Failed to insert employees"
        )

        raise