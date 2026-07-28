from fastapi import APIRouter
from sqlalchemy import text

from ..database import SessionLocal
from ..cache import redis_client


router = APIRouter(
    tags=["Health"]
)


@router.get("/health")
def health():

    db_status = "OK"
    redis_status = "OK"


    # Check PostgreSQL

    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()

    except Exception:
        db_status = "ERROR"


    # Check Redis

    try:
        redis_client.ping()

    except Exception:
        redis_status = "ERROR"


    overall_status = (
        "healthy"
        if db_status == "OK" and redis_status == "OK"
        else "unhealthy"
    )


    return {
        "status": overall_status,
        "database": db_status,
        "redis": redis_status
    }