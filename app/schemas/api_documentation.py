from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ApiDocumentationBase(BaseModel):
    name: str
    description: Optional[str] = None

class ApiDocumentationCreate(ApiDocumentationBase):
    pass

class ApiDocumentationUpdate(ApiDocumentationBase):
    name: Optional[str] = None

class ApiDocumentationInDBBase(ApiDocumentationBase):
    id: Optional[int] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class ApiDocumentation(ApiDocumentationInDBBase):
    pass

class ApiDocumentationInDB(ApiDocumentationInDBBase):
    pass
