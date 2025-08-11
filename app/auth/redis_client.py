# app/auth/redis_client.py
import os
from typing import Optional
from redis.asyncio import Redis

_redis: Optional[Redis] = None

def get_redis() -> Redis:
    global _redis
    if _redis is None:
        url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
        _redis = Redis.from_url(url, encoding="utf-8", decode_responses=True)
    return _redis

async def add_to_blacklist(jti: str, exp_seconds: int) -> None:
    r = get_redis()
    await r.setex(f"jwt:blacklist:{jti}", exp_seconds, "1")

async def is_blacklisted(jti: str) -> bool:
    r = get_redis()
    return bool(await r.exists(f"jwt:blacklist:{jti}"))
