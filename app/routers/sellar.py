from datetime import datetime,timedelta
from typing import Any, List
from uuid import uuid4
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
import jwt
from sqlmodel import func, select
from app.auth.oauth2 import verifyToken
from app.schema.login_schema import LoginSchema
from app.schema.reg_schema import registerCreates
from app.database.models import Auth, userDetails
from app.database.session import get_session
from passlib.context import CryptContext
from app.config import tokensettings
from sqlalchemy.ext.asyncio import AsyncSession
from app.schema.user_filter import UserFilterReq
from app.services.notificationService import NotificationService
from app.validations.strong_pass import strongPassword

router = APIRouter(prefix="/userRegister")


pass_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/add")
async def registration(
    sellar_data: registerCreates,
    background_tasks: BackgroundTasks,
    session: AsyncSession = Depends(get_session),
   
):
    # Check if email already exists in Authentication
    statement = select(Auth).where(Auth.email == sellar_data.email)
    result = await session.execute(statement)
    exists_user = result.scalar_one_or_none()

    if exists_user:
        raise HTTPException(status_code=401, detail="Email already exists")
    
    if not strongPassword(sellar_data.password):
        raise HTTPException(status_code=400,
                detail="Password is too weak. Use at least 1 uppercase, 1 lowercase, 1 number, 1 special character and minimum 8 characters.")

    # Store in Authentication table
    auth = Auth(
        email=sellar_data.email,
        password=pass_context.hash(sellar_data.password)
    )
    session.add(auth)
    await session.commit()
    await session.refresh(auth)
  


  # Store in Sellar table using auth.id a
  # s foreign key
    sellar = userDetails(
        firstName=sellar_data.firstName,
        lastName=sellar_data.lastName,
        age=sellar_data.age,
        email=sellar_data.email,
        role = sellar_data.role,
        password=pass_context.hash(sellar_data.password),
        auth =auth
    )
    
    session.add(sellar)
    await session.commit()
    await session.refresh(sellar)
    #call Notification service
    notifier = NotificationService()
    await notifier.notify(
    role=sellar.role,
    recipient=[sellar.email],
    context={
        "name": sellar.firstName,
        "email": sellar.email,
        "role": sellar.role
    },
    task=background_tasks
    )

    return {
        "message": "User registered successfully. Email will be sent in background.",
        "user": sellar
    }
@router.post("/login")
async def login(login_data: LoginSchema, session: AsyncSession = Depends(get_session)):
    statement = select(userDetails).where(userDetails.email == login_data.email)
    result = await session.execute(statement)
    user = result.scalars().first()

    if not user or not pass_context.verify(login_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    jti = str(uuid4())
    
    payload = {
        "sub": user.email,
        "jti": jti,
        "exp": datetime.utcnow() + timedelta(seconds=30) 
    }

    access_token = jwt.encode(
        payload,
    
        tokensettings.JWT_SECRET,
        algorithm=tokensettings.JWT_ALGORITHM
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "message": "Login successful"
    }

# @router.get("logout")
# async def logoutList():


@router.post("/all", response_model=List[userDetails])
async def get_all_users(
    filters: UserFilterReq,
    session: AsyncSession = Depends(get_session),
    current_user: userDetails = Depends(verifyToken)
):
    offset = (filters.pageNo - 1) * filters.noOfData

    allData = select(userDetails)

    # name filter
    if filters.nameSearch:
        allData = allData.where(func.lower(userDetails.firstName).like(f"%{filters.nameSearch.lower()}%"))

    allData = allData.offset(offset).limit(filters.noOfData)

    result = await session.execute(allData)
    users = result.scalars().all()

    if not users:
        raise HTTPException(status_code=404, detail="No users found")

    return users

@router.get("/{id}")
async def getUserId(id: int,session: AsyncSession = Depends(get_session), current_user: userDetails = Depends(verifyToken))-> dict[str, Any]:
    statement = select(userDetails).where(userDetails.id == id)
    result = await session.execute(statement)
    users = result.scalars().first()
    print(users)
    if not users:
        raise HTTPException(status_code=404, detail="No users found in this id")

    return {
        "data": users
    }


@router.put("/update/{id}")
async def update_user(
    id: int,
    updated_data: registerCreates,
    session: AsyncSession = Depends(get_session),
    current_user: userDetails = Depends(verifyToken)
):
    pass
    result = await session.execute(select(userDetails).where(userDetails.id == id))
    existing_user = result.scalar_one_or_none()

    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")

    # Check if email is changing and already exists 
    if updated_data.email != existing_user.email:
        email_check = await session.execute(
            select(userDetails).where(userDetails.email == updated_data.email)
        )
        email_exists = email_check.scalar_one_or_none()

        if email_exists:
            raise HTTPException(
                status_code=409,
                detail="Email already in use by another account"
            )

    # Don't allow password update
    data = updated_data.model_dump(exclude_none=True, exclude={"password"})

    for key, value in data.items():
        setattr(existing_user, key, value)

    await session.commit()
    await session.refresh(existing_user)

    return {
        "message": "User updated successfully",
        "user": existing_user
    }