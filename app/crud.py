from sqlalchemy.orm import Session
from . import models


def create_employee(db: Session, employee_data: dict):
    employee = models.Employee(**employee_data)
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


def get_employee(db: Session, employee_id: int):
    return (
        db.query(models.Employee)
        .filter(models.Employee.id == employee_id)
        .first()
    )


def get_employees(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    department: str = None,
    status: str = None,
):
    query = db.query(models.Employee)

    if department:
        query = query.filter(models.Employee.department == department)

    if status:
        query = query.filter(models.Employee.status == status)

    return query.offset(skip).limit(limit).all()

def create_many_employees(db, dataframe):
    employees = []

    for _, row in dataframe.iterrows():
        employee = models.Employee(
            name=row["name"],
            department=row["department"],
            salary=row["salary"],
            hire_date=row["hire_date"].date(),
            status=row["status"],
            email=row["email"],
        )

        employees.append(employee)

    db.add_all(employees)
    db.commit()

    return len(employees)