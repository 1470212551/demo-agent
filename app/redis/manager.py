import redis.asyncio as redis
from redis.asyncio import ConnectionPool

class RedisManager:
    def __init__(self):
        self.pool = None
        self.client = None

    async def init(self, **kwargs):
        if self.client:
            return
        self.pool = ConnectionPool(decode_responses=True, **kwargs)
        self.client = redis.Redis(connection_pool=self.pool)
        await self.client.ping()

    async def get(self, key):
        return await self.client.get(key)

    async def set(self, key, value, ex=None):
        return await self.client.set(key, value, ex=ex)

    async def delete(self, key):
        return await self.client.delete(key)

    async def close(self):
        if self.client:
            await self.client.close()

redis_manager = RedisManager()
