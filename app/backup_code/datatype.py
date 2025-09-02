from enum import Enum
from pydantic import BaseModel, Field


class SavedDataStatus(Enum):
    address1 = 'chennai'
    address2 = 'madurai'

class SavedData(BaseModel):
    name: str = Field(..., max_length=6) # allow only 6 characters
    age: int = Field(..., ge=18) #allow age is gretter then 18
    address: str


class PatchData(BaseModel):
    address : SavedDataStatus