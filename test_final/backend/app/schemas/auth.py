# backend/app/schemas/auth.py
from pydantic import BaseModel, Field
from typing import Optional

class Token(BaseModel):
    access_token: str
    token_type: str

class UserLogin(BaseModel):  # ✅ Простая схема для входа
    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=100)
    email: str = Field(..., max_length=255)  # Было EmailStr, заменено на str
    full_name: str
    password: str = Field(..., min_length=6)
    role: str
    department: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    full_name: str
    role: str
    department: Optional[str]
    is_active: bool
    
    class Config:
        from_attributes = True