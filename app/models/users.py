from pydantic import BaseModel,EmailStr
from typing import Optional
from sqlmodel import SQLModel ,Field
from datetime import datetime

class User(SQLModel, table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    name:Optional[str]=Field(default=None)
    email:Optional[str]=Field(default=None)
    password:Optional[str]=Field(default=None)
    address:Optional[str]=Field(default=None)

class UserCreateDTO(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str = "user"

class UserUpdateDTO(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None

class UserResponseDTO(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str
    is_active: bool
    created_at: datetime

class UserListResponseDTO(BaseModel):
    total: int
    users: list[UserResponseDTO]