from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from .database import engine, Base, SessionLocal
from . import models

from .routers import data, analytics, health
from .auth import router as auth_router
from .init_admin import create_admin_user


# Create all database tables
Base.metadata.create_all(bind=engine)


# Create default admin user
db = SessionLocal()

try:
    create_admin_user(db)

finally:
    db.close()


app = FastAPI(
    title="Employee Analytics API",
    version="1.0.0"
)


# Register routers
app.include_router(auth_router)
app.include_router(data.router)
app.include_router(analytics.router)
app.include_router(health.router)


@app.exception_handler(SQLAlchemyError)
async def sqlalchemy_exception_handler(request, exc):

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Database error occurred."
        },
    )


@app.get("/")
def root():

    return {
        "message": "Employee Analytics API is running!"
    }