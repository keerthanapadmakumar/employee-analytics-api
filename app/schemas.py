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


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    role: str

    class Config:
        from_attributes = True