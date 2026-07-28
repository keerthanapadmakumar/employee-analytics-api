import json

import redis

from .config import settings


redis_client = redis.Redis.from_url(
    settings.REDIS_URL,
    decode_responses=True
)


def get_cache(key):
    try:
        data = redis_client.get(key)

        if data is None:
            return None

        return json.loads(data)

    except redis.RedisError:
        return None


def set_cache(key, value, ttl=300):
    try:
        redis_client.setex(
            key,
            ttl,
            json.dumps(value)
        )

    except redis.RedisError:
        pass