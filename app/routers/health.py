import logging

from fastapi import APIRouter
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
import redis

from ..cache import redis_client
from ..database import SessionLocal


logger = logging.getLogger(__name__)


router = APIRouter(
    tags=["Health"]
)


@router.get("/health")
def health():

    db_status = "OK"
    redis_status = "OK"

    db = None

    # Check PostgreSQL
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))

    except SQLAlchemyError as error:

        logger.exception(
            "Database health check failed"
        )

        db_status = "ERROR"

    finally:

        if db:
            db.close()

    # Check Redis
    try:
        redis_client.ping()

    except redis.RedisError as error:

        logger.exception(
            "Redis health check failed"
        )

        redis_status = "ERROR"

    overall_status = (
        "healthy"
        if db_status == "OK" and redis_status == "OK"
        else "unhealthy"
    )

    return {
        "status": overall_status,
        "database": db_status,
        "redis": redis_status,
    }