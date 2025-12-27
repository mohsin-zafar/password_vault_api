from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class PasswordCreate(BaseModel):
    service_name: str
    username: str
    password: str
    email: Optional[str] = None


class PasswordUpdate(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None
    email: Optional[str] = None


class PasswordResponse(BaseModel):
    id: int
    service_name: str
    username: str
    password: str
    email: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
