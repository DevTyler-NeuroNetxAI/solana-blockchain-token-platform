from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UserAuthenticationBase(BaseModel):
    name: str
    description: Optional[str] = None

class UserAuthenticationCreate(UserAuthenticationBase):
    pass

class UserAuthenticationUpdate(UserAuthenticationBase):
    name: Optional[str] = None

class UserAuthenticationInDBBase(UserAuthenticationBase):
    id: Optional[int] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class UserAuthentication(UserAuthenticationInDBBase):
    pass

class UserAuthenticationInDB(UserAuthenticationInDBBase):
    pass
