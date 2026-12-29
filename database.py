from sqlalchemy.ext.asyncio import AsyncSession,async_sessionmaker,create_async_engine
from sqlalchemy.orm import DeclarativeBase

SQLALCHEMY_URL='sqlite+aiosqlite:///./blog.db'

engine=create_async_engine(
    SQLALCHEMY_URL,
    connect_args={'check_same_thread':False}
)

asyncsession= async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

class base(DeclarativeBase):
    pass

async def get_db():
    async with asyncsession() as session:
        yield session