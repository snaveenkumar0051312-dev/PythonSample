from pydantic import BaseModel, Field
from typing import Optional

class UserFilterReq(BaseModel):
    pageNo: int = Field(..., gt=0)
    noOfData: int = Field(..., gt=0)
    nameSearch: Optional[str] = ""
