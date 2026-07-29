import json
import logging

import redis

from .config import settings


logger = logging.getLogger(__name__)


redis_client = redis.Redis.from_url(
    settings.REDIS_URL,
    decode_responses=True,
)


def get_cache(key: str):
    """
    Retrieve cached data from Redis.
    Returns None if the key doesn't exist or Redis is unavailable.
    """

    try:
        data = redis_client.get(key)

        if data is None:
            return None

        return json.loads(data)

    except redis.RedisError as error:
        logger.error(
            "Redis GET failed for key '%s': %s",
            key,
            error,
        )
        return None

    except json.JSONDecodeError as error:
        logger.error(
            "Invalid JSON found in Redis for key '%s': %s",
            key,
            error,
        )
        return None


def set_cache(
    key: str,
    value,
    ttl: int = 300,
):
    """
    Store data in Redis.
    """

    try:
        redis_client.setex(
            key,
            ttl,
            json.dumps(value),
        )

    except redis.RedisError as error:
        logger.error(
            "Redis SET failed for key '%s': %s",
            key,
            error,
        )