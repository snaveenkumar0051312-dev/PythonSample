from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel
from app.config import settings
from app.database.models import Auth, userDetails, role # noqa: F401

engine = create_async_engine( 
    url=  settings.POSTGRES_URL,
    echo= True,
) 

async def Create_tables():
    async with engine.begin() as connection:
       await connection.run_sync(SQLModel.metadata.create_all)


async def get_session():
    async_session = sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit= False,
    )
    async with async_session() as session:
         yield session


sessionDep = Annotated[AsyncSession, Depends(get_session)] 