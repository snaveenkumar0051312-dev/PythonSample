from fastapi import FastAPI

from app.database.session import Create_tables
# from app.databases import DataBase
from contextlib import asynccontextmanager
from app.routers.router import master_routers

@asynccontextmanager
async def lifesapan_handler(app: FastAPI):
    await Create_tables()
    yield
    print('stop server...')
 


app = FastAPI(lifespan=lifesapan_handler)
app.include_router(master_routers)
# db = DataBase()
