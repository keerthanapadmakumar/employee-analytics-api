from sqlalchemy.orm import Session

from .models import Employee


def get_employees(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    department: str | None = None,
    status: str | None = None,
):
    query = db.query(Employee)

    if department:
        query = query.filter(
            Employee.department == department
        )

    if status:
        query = query.filter(
            Employee.status == status
        )

    employees = (
        query
        .order_by(Employee.id)
        .offset(skip)
        .limit(limit)
        .all()
    )

    return employees


def get_employee(
    db: Session,
    employee_id: int,
):
    return (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )


def create_many_employees(
    db: Session,
    df,
):
    employees = []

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