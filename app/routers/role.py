from typing import Any, List
from fastapi import APIRouter, Depends
from sqlmodel import desc, select


from app.database.models import role
from app.database.session import get_session
from sqlalchemy.ext.asyncio import AsyncSession

from app.schema.role_schema import createRole


router = APIRouter(prefix = "/roleMaster")

@router.post("/add")
async def roleadd(role_data: createRole, session: AsyncSession = Depends(get_session)) -> dict[str,Any]:
    result = await session.execute(select(role).order_by(desc(role.id)).limit(1))
    last_data = result.scalars().first()
    if last_data:
        last_number = int(last_data.id.replace("RLE_ID_", ""))
        new_number = last_number + 1 
    else:
         new_number = 1


    new_id = f"RLE_ID_{new_number:05d}"


    store = role(
        id = new_id,
        role = role_data.role
    )
    session.add(store)
    await session.commit()
    await session.refresh(store)
    return{
        "status": "success",
        "role":  store.model_dump() 
    }

@router.get("/all", response_model=List[role])
async def get_all_roles(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(role))
    allData = result.scalars().all()
    return allData


