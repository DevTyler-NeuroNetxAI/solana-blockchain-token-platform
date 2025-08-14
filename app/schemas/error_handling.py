from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ErrorHandlingBase(BaseModel):
    name: str
    description: Optional[str] = None

class ErrorHandlingCreate(ErrorHandlingBase):
    pass

class ErrorHandlingUpdate(ErrorHandlingBase):
    name: Optional[str] = None

class ErrorHandlingInDBBase(ErrorHandlingBase):
    id: Optional[int] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class ErrorHandling(ErrorHandlingInDBBase):
    pass

class ErrorHandlingInDB(ErrorHandlingInDBBase):
    pass
