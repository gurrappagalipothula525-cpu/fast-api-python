from pydantic import BaseModel
from typing import Optional
from sqlmodel import SQLModel ,Field

class User(SQLModel, table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    name:Optional[str]=Field(default=None)
    email:Optional[str]=Field(default=None)
    password:Optional[str]=Field(default=None)
    address:Optional[str]=Field(default=None)