import os

from dotenv import load_dotenv

load_dotenv()


class Settings:

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@db:5432/employee_db",
    )

    REDIS_URL = os.getenv(
        "REDIS_URL",
        "redis://redis:6379/0",
    )

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "CHANGE_THIS_TO_A_LONG_RANDOM_SECRET_KEY",
    )

    ALGORITHM = os.getenv(
        "ALGORITHM",
        "HS256",
    )

    ACCESS_TOKEN_EXPIRE_MINUTES = int(
        os.getenv(
            "ACCESS_TOKEN_EXPIRE_MINUTES",
            60,
        )
    )


settings = Settings()