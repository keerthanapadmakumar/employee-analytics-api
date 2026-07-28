from datetime import date
from pydantic import BaseModel, EmailStr


class EmployeeBase(BaseModel):
    name: str
    department: str
    salary: float
    hire_date: date
    status: str
    email: EmailStr


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeResponse(EmployeeBase):
    id: int

    class Config:
        from_attributes = True