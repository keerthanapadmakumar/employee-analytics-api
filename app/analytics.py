import pandas as pd
from sqlalchemy.orm import Session
from .models import Employee
from .cache import get_cache, set_cache

def get_summary(db):
    cached = get_cache("summary")

    if cached:
        return cached

    employees = db.query(Employee).all()

    if not employees:
        return {}

    df = pd.DataFrame([
        {
            "department": e.department,
            "salary": e.salary
        }
        for e in employees
    ])

    summary = (
        df.groupby("department")
        .agg(
            headcount=("department", "count"),
            avg_salary=("salary", "mean"),
            total_spend=("salary", "sum")
        )
        .round(2)
        .to_dict(orient="index")
    )

    set_cache("summary", summary)

    return summary

def get_hiring_trends(db):
    cached = get_cache("trends")

    if cached:
        return cached

    employees = db.query(Employee).all()

    if not employees:
        return {}

    df = pd.DataFrame([
        {
            "hire_date": e.hire_date
        }
        for e in employees
    ])

    df["hire_date"] = pd.to_datetime(df["hire_date"])

    trends = (
        df.set_index("hire_date")
        .resample("ME")
        .size()
        .to_dict()
    )

    set_cache("trends", trends)

    return trends