from pydantic import BaseModel
from typing import Optional
from sqlmodel import SQLModel ,Field

class Departments(SQLModel, table=True):
    department_id:Optional[int]=Field(default=None,primary_key=True)
    department_name:Optional[str]=Field(default=None)
    