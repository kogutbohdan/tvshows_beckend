from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker,AsyncSession
from settings import settings



engine=create_async_engine(settings.get_url())

session=async_sessionmaker(engine,expire_on_commit=False)


async def get_db():
    async with session() as db:
        try:
            yield db
            await db.commit()
        except:
            await db.rollback()
            raise