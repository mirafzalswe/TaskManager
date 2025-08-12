from pydantic import BaseModel
from typing import Optional

from datetime import datetime 

class TaskCreate(BaseModel):
    title: str 
    description: Optional[str] = None 
    completed: Optional[bool] = False

class TaskUpdate(BaseModel):
    title: Optional[str] = None 
    description: Optional[str] = None 
    completed: Optional[bool] = None

class TaskOut(BaseModel):
    id: int 
    title: str
    description: Optional[str] = None 
    completed: Optional[bool] = False
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True