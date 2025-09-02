from pydantic import EmailStr
from sqlmodel import Relationship, SQLModel, Field

class userDetails(SQLModel, table=True):
    __tablename__ = "userDetails"
    id: int = Field(default= None, primary_key = True)
    firstName: str
    lastName: str
    age: int = Field(ge=18)
    email: EmailStr
    password: str
    role: str
    user_id: int = Field(foreign_key="loginAuth.id", unique= True)
   
    auth: "Auth" = Relationship(back_populates="user")
    
# table for auth
class Auth(SQLModel, table=True):
    __tablename__ = "loginAuth"
    id: int = Field(default= None, primary_key = True)
    email: EmailStr
    password: str
    user: "userDetails" = Relationship(back_populates="auth", sa_relationship_kwargs={"cascade": "all, delete-orphan"})

# table for role
class role(SQLModel, table=True):
    __tablename__ = "role"
    id: str = Field(default=None,primary_key=True)
    role: str
