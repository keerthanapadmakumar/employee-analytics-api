from fastapi import APIRouter
from sqlalchemy import text

from ..database import SessionLocal
from ..cache import redis_client

router = APIRouter(tags=["Health"])


@router.get("/health")
def health():
    db_status = "OK"
    redis_status = "OK"

    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()
    except Exception:
        db_status = "ERROR"

    try:
        redis_client.ping()
    except Exception:
        redis_status = "ERROR"

    return {
        "database": db_status,
        "redis": redis_status
    }