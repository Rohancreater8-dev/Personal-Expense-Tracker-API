from pydantic import BaseModel,Field
from datetime import date


class ExpenseCreate(BaseModel):
    title:str = Field(min_length=1)
    amount:float = Field(gt=0)
    category:str = Field(min_length=1)
    description:str
    date:date

class ExpenseResponse(BaseModel):
    id:int
    title:str
    amount:float
    category:str
    description:str
    date:date

    class Config:
        orm_mode=True

class ExpenseUpdate(BaseModel):
    title:str = Field(min_length=1)
    amount:float = Field(gt=0)
    category:str = Field(min_length=1)
    description:str
    date:date


