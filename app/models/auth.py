from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class LoginRequestDTO(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

class LoginResponseDTO(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    email: EmailStr
    role: str

class LogoutResponseDTO(BaseModel):
    message: str

class RegisterRequestDTO(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(min_length=8)
    role: str = "user"