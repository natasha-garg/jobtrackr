from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from app.models import StatusEnum

# --- Auth ---
class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    email: str
    username: str
    created_at: datetime
    model_config = {"from_attributes": True}

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

# --- Applications ---
class ApplicationCreate(BaseModel):
    company: str
    role: str
    status: StatusEnum = StatusEnum.APPLIED
    location: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    job_url: Optional[str] = None
    portal_username: Optional[str] = None
    portal_password: Optional[str] = None   
    notes: Optional[str] = None
    applied_date: Optional[datetime] = None

class ApplicationUpdate(BaseModel):
    company: Optional[str] = None
    role: Optional[str] = None
    status: Optional[StatusEnum] = None
    location: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    job_url: Optional[str] = None
    notes: Optional[str] = None
    applied_date: Optional[datetime] = None

class ApplicationOut(ApplicationCreate):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    model_config = {"from_attributes": True}