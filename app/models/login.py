from pydantic import BaseModel
from typing import Optional
from sqlmodel import SQLModel ,Field

class Login(SQLModel, table=True):
    email:Optional[str]=Field(default=None)
    password:Optional[str]=Field(default=None)
    