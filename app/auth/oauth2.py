from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
import jwt
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.config import tokensettings
from app.database.models import userDetails
from app.database.session import get_session

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="userRegister/login")

async def verifyToken(token: str = Depends(oauth2_scheme), session: AsyncSession = Depends(get_session)):
    try:
        payload = jwt.decode(token, tokensettings.JWT_SECRET, algorithms=[tokensettings.JWT_ALGORITHM])
        email: str = payload.get("sub")
        if not email:
            raise HTTPException(status_code=401, detail="Invalid token payload")

        result = await session.execute(select(userDetails).where(userDetails.email == email))
        user = result.scalars().first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        return user

    except jwt.PyJWTError:
        raise HTTPException(status_code=403, detail="Invalid or expired token")
