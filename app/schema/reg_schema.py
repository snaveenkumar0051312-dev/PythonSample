from pydantic import BaseModel, EmailStr, Field


class registerCreates(BaseModel):
    firstName: str
    lastName: str
    age: int = Field(..., ge=18)
    email: EmailStr
    password: str
    role: str