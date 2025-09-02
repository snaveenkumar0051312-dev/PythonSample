from fastapi import APIRouter
from app.routers import sellar, role
master_routers = APIRouter()
master_routers.include_router(sellar.router)
master_routers.include_router(role.router)