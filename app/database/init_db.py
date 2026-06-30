from app.database.base import Base
from app.database.engine import engine


async def create_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
